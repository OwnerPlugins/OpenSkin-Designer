# 18. Troubleshooting

| What you see | What to do |
| --- | --- |
| "No catalogs on this PC yet" | **Tools → Image Catalog... → Download / Update** |
| "This catalog cannot be read" | The file is damaged: **Download / Update** again |
| "Choose the image first in Tools > Image Catalog" | Choose the image in Image Catalog |
| Download failed | Check the internet connection and the catalogs address; try later |
| Many errors for renderers or converters of the skin (e.g. Aglare*) | **Skin components...** in the check window ([chapter 10](10-check-skin.md)) |
| Errors for `BP_PKT`, `EGPosterVod`... | They belong to plugins: fine if the plugin is installed on the receiver |
| "This element is no longer in the skin" | You changed it after the check: run the check again |
| A screen is drawn without background | The background image is missing: OSD draws a dark background instead; check the image path |
| An image is not shown | Check the path: absolute receiver paths (`/usr/share/...`) are looked up in the `skins` folder and in the skin folder |
| A font looks wrong | Copy the font file into the `fonts` folder, or set a **Fallback font** |
| Resolution warning when pasting | The screen is bigger than the skin; resize it or use **Convert Skin** |
| The new screen went into an include | The include (or one of its screens) was selected: select the `skin` row, or drag the screen to the root |
| Drag and drop does not start | Only screens in the root or in an include can be dragged, not widgets |
| Color buttons doubled | The screen uses a `<panel>` for its buttons: remove one of the two, or press Undo |
| A premium menu says "requires a premium license" | **Tools → License** |
| The program behaves strangely after an update | Settings and license were saved in a backup folder in `%TEMP%` before the update |
| Everything is magenta | Colors not found: check the log for the include that was not found |
| The designer hangs (wait cursor) | Open **? → Log → Open log file**: the last lines say which screen and element were being drawn |
| "Missing fonts" in the status bar | Copy the listed font files into the `fonts` folder of OSD or of the skin, then reopen the skin |

## Log

OSD writes what it does to a log (lines start with `[SKIN]`, `[COLORS]`, `[BUTTONS]`, `[COVERAGE]`...). When you report a problem, attach the log and the skin.

The log is `%TEMP%\OpenSkinDesigner\log.txt` (the previous session is in `log.previous.txt`). **? → Log** chooses how much is written (Off, Normal = errors and warnings, Detailed = slow) and opens the log or its folder.

## Where to get help

- Issues on the GitHub repository of OpenSkin Designer.
- The Linuxsat-support.com forum.
