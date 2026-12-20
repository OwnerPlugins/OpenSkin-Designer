# Enigma2 skin catalogs

Machine-readable catalogs that tell OpenSkin Designer what each Enigma2 image supports:
skin attributes and their accepted values, XML tags, renderers, converters (with their
arguments), screens with the widgets they expect, skin parameters, fonts and colors.

They are generated from the public enigma2 source repositories, so they stay current
without manual work.

## Where the catalogs are published

A GitHub Action (`.github/workflows/catalogs.yml`) rebuilds them every night and on demand,
and publishes them to the **`catalogs`** branch of this repository:

```
https://raw.githubusercontent.com/OwnerPlugins/OpenSkin-Designer/catalogs/index.json
https://raw.githubusercontent.com/OwnerPlugins/OpenSkin-Designer/catalogs/<image>.json
```

| File | Content |
| --- | --- |
| `index.json` | The images available, with branch and file name |
| `<image>.json` | The catalog of one image (used by OpenSkin Designer) |
| `<image>.md` | The same catalog in readable form |
| `compare.md` / `compare.json` | What differs between the images |

## Images

The list lives in `images.json`. Each entry has an `id`, a display `name`, the git `repo`
URL, the `branch` and the plugin repositories scanned with it.

- **Add** an image: copy an entry and change `id`, `name`, `repo` and `branch`.
- **Change** an image: edit its `repo` or `branch`.
- **Remove** an image: set `"enabled": false`, or delete the entry.
- **Plugins**: list them under `plugins`; an empty `branch` means the default branch.
- **Subfolder**: when enigma2 is not at the root of the repository (for example HD Satelit keeps
  it in `enigma2/`), set `path` to that folder.

## Running it locally

Needs git and Python 3.10 or newer (3.12+ recommended). Nothing is written to GitHub.

```
python catalogs/build_catalogs.py                     # all enabled images
python catalogs/build_catalogs.py --only openatv      # one image
```

Sources are cached in `catalogs/cache`, results go to `catalogs/out` (both git-ignored).

## Scripts

| Script | Purpose |
| --- | --- |
| `build_catalogs.py` | Downloads the sources listed in `images.json` and builds every catalog |
| `e2catalog.py` | Builds the catalog of one enigma2 source tree |
| `e2compare.py` | Compares several catalogs |

## Limits

The catalogs come from static analysis of the Python code:

- skin names computed at runtime and widgets created in loops are not seen;
- `Setup` screens take their layout from `setup.xml`, which is not read yet;
- converter arguments and renderer attributes are best-effort: roughly one converter in
  three reads its arguments in a way the script does not recognize.

## Changes between two runs

`e2diff.py` compares the new catalogs with the ones published on the `catalogs` branch and
writes `CHANGES.md` / `changes.json` (latest run) and `CHANGES-HISTORY.md` (every run with
changes, newest first). The workflow runs it before publishing and shows the report in the
job summary. A new attribute or value there (for example `ringWidth` and
`orientation="orCircular"` in openATV, 20 December 2026) is something the designer
preview may have to learn.

    python catalogs/e2diff.py --old prev --new out --md out/CHANGES.md
