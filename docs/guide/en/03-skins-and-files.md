# 3. Opening, creating and saving skins

## Open a skin

| Command | Use it for |
| --- | --- |
| **File → Open** | A skin inside the `skins` folder of OSD |
| **File → Open skin from folder...** | A skin anywhere: another disk, a network share, a cloned repository |
| **File → Open other XML from same folder...** | Another XML of the same skin, for example `skin_alt.xml` |
| **File → Open Screen** | A single screen saved as its own XML file |
| **File → Import Screen** | Copy the screens of an XML file into the open skin (all screens of the file are imported) |

When a skin opens, OSD reads `skin.xml` and every file it includes, and shows them in the tree. The title bar shows the skin name and its resolution, for example *Aglare-FHD – 1920x1080*.

## Create a new skin

1. **File → New** (or the *Create new skin* button).
2. Choose the resolution: 1280x720 (HD), 1366x768, 1920x1080 (FHD), 2560x1440 (WQHD), 3840x2160 (UHD) or 1920x2160.
3. Give the skin a name. OSD creates the folder `skins\<name>` with a basic `skin.xml` and opens it. If the folder exists, it asks before overwriting.

## Include files

Big skins split their screens over several files:

```xml
<skin>
  <include filename="skin_templates.xml"/>
  <screen name="InfoBar" ...> ... </screen>
</skin>
```

- An include shows in the tree as **include : file name**, with its screens below it.
- Select an include node to see its content in the Code tab; **Sync** writes the change to the include file.
- **Element → Create New Include File** creates an empty include and adds it to the skin.
- **Right-click a screen → Create Include** moves the selected screens into a new include file.
- **Right-click → Expand all** opens every include node.
- Screens inside an include are edited like the others (Code tab, designer, property grid, Undo); the changes are saved in the included file.
- An include with `conditional="..."` is marked **[?]** in gold: Enigma2 loads it only when the screen or plugin named there exists; OSD always loads it.
- If an include path names another skin folder (the skin was renamed), OSD looks for the file inside the open skin and writes a warning in the log.
- Colors, fonts, window styles and the resolution are read from every include, in the same order as Enigma2: the last definition wins.

Changes to includes stay in memory until you save, like changes to `skin.xml`.

## Save

- **File → Save** (or the Save button) writes `skin.xml` **and every include file** that is open in the tree.
- **File → Save As** saves the skin under a new name.
- When you close or open another skin with unsaved changes, OSD asks: **Yes** = save and continue, **No** = continue without saving, **Cancel** = stay.
- **Auto-save** (Preferences) can save every few minutes.

OSD also keeps backup copies of the files it rewrites in the skin folder; old backups can be cleaned up.

## Files OSD adds to a skin folder

| File | Written by | Used by Enigma2? |
| --- | --- | --- |
| `osd_colors.json` | Color Profiles | No, ignored |
| `osd_buttons.json` | Color Buttons | No, ignored |

You can delete them; you only lose the saved profiles or button style.
