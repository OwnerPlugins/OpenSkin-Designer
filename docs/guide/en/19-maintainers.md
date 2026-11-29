# 19. For maintainers

This chapter is for whoever maintains OpenSkin Designer: catalogs, translations, this guide and the build.

## Catalogs

The catalogs are built by GitHub Actions in the public repository `OwnerPlugins/OpenSkin-Designer` and published to the **`catalogs`** branch. OSD downloads them from
`https://raw.githubusercontent.com/OwnerPlugins/OpenSkin-Designer/catalogs/`.

| File | Role |
| --- | --- |
| `catalogs/images.json` | The images: `id`, `name`, `repo`, `branch`, optional `path`, `plugins` |
| `catalogs/e2catalog.py` | Reads one enigma2 source tree and writes its catalog (JSON + Markdown) |
| `catalogs/build_catalogs.py` | Clones the sources listed in `images.json` and builds every catalog |
| `catalogs/e2compare.py` | Compares the catalogs (`compare.md`, `compare.json`) |
| `.github/workflows/catalogs.yml` | Runs the build on a schedule, by hand, and on pull requests |

**Add an image:** copy an entry of `images.json` and change `id`, `name`, `repo`, `branch`. If enigma2 is in a subfolder of the repository, set `path` (HD Satelit: `"path": "enigma2"`). Open a pull request: the workflow builds without publishing; after the merge it publishes.

```json
{"id": "openspa", "name": "OpenSPA", "enabled": true,
 "repo": "https://github.com/OpenSPA/dvbapp2.git", "branch": "master", "plugins": []}
```

**Schedule:** the line `- cron: "17 3 1,15 * *"` in `catalogs.yml` runs the build on the 1st and 15th of each month at 03:17 UTC. Run it by hand from **Actions → catalogs → Run workflow**.

**Locally:** `python catalogs/build_catalogs.py --only openatv` builds into `catalogs/out`.

Requests from **Suggest an image...** arrive as issues titled *Add image to the catalogs: ...*.

## Translations

Each language is a file `e2skinner2/languages/<Language>.lng` with one line per text:

```
English text::Translated text
```

A new line inside a text is written `\n`. A key may end with `:` (`Error:::Errore:`).

`tools/update_languages.py` (development repository) finds the texts used in the sources (`GetTranslation("...")`, `T("...")`, color profile roles), adds the missing ones to every `.lng` file, and translates them with the cache `translation_cache.json` or Google Translate:

```
python tools/update_languages.py --dry-run          # what is missing
python tools/update_languages.py                    # update all languages
python tools/update_languages.py --only Deutsch.lng # one language
```

Existing lines are never changed. Texts whose placeholders (`{0}`) would change are left in English and listed at the end.

## This guide

The guide is Markdown in `docs/guide/<language>/` of the public repository, one file per chapter. To change it, edit the file on GitHub and commit.

The workflow `.github/workflows/guide.yml` turns it into PDF files (`OpenSkinDesigner-Guide-en.pdf`, one per language folder) and publishes them to the **`guide`** branch. **? → User guide** in OSD opens the online guide; **? → User guide (PDF)** downloads the latest PDF next to the program and opens it, so it also works offline later. Both use the language of the program when that translation exists, otherwise English.

To translate: copy `docs/guide/en` to `docs/guide/<code>` and translate the files; the workflow builds that PDF too. Then add the code to the list of guide languages in `fMain.cs`.

Screenshots go into `docs/guide/images/` and are referenced as `../images/name.png`.

## Build and installer

- Development sources: private repository `OwnerPlugins/OpenSkinDeveloper`, folder `e2skinner2` (.NET 10, WinForms, Windows only).
- Publish into a folder (`dotnet publish e2skinner2\OpenSkinDesigner.csproj -c Release -r win-x64 -o publish`), then run the Inno Setup script `script.iss` to build the installer.
- The version is in `OpenSkinDesigner.csproj` and `Properties/AssemblyInfo.cs`; the changelog shown in About is in `Frames/fAbout.cs`.
