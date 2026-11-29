# 1. Getting started

## Install

1. Download the installer `OpenSkinDesigner_Setup.exe` from the releases of the repository, or the zip with the program files.
2. Run the installer and keep the proposed folder, or choose another one.
3. Start **OpenSkin Designer** from the Start menu.

OSD runs on **Windows 10 and 11** (64 bit). It needs no extra runtime: everything is inside the program folder.

The program folder holds, next to `OpenSkinDesigner.exe`:

| Folder or file | What it is |
| --- | --- |
| `skins` | The skins you open with **File → Open** |
| `fonts` | Fonts used to draw the screens |
| `templates` | XML templates of the **Template** menu |
| `languages` | Translations (`*.lng`) |
| `catalogs` | Image catalogs downloaded with **Image Catalog** |
| `skin_components` | Renderers and converters copied from the receiver |
| `license.lic` | Your premium license, after activation |

Your settings are saved in `%AppData%\OpenSkinDesigner\settings.json`.

## First start

1. OSD opens with an empty designer.
2. Choose the language in **Settings → Preferences → Language**. The menus change at once.
3. Open a skin with **File → Open** (skins inside the `skins` folder) or **File → Open skin from folder...** (any folder, also on the network).
4. Choose the image the skin is made for in **Tools → Image Catalog...** (see [chapter 9](09-image-catalog.md)). It is optional, but autocomplete, the skin check and the premium tools use it.

## Free and premium

Most of OSD is free. Some tools need a premium license: Screen Coverage, Color Profiles, Color Buttons, Telnet, import and export to the receiver, Skin Information and the Skin Converter. The full list is in the [contents](README.md#free-and-premium-at-a-glance).

To activate a license:

1. Open **Tools → License**.
2. Fill in **Name**, **Email** and **Activation Key**, then press **Activate**.
3. The About window (**? → Information**) then shows *License: Premium*.

For a key, contact the author (the address is shown in the License window).

## Updates

**? → Check for updates** compares your version with the latest one on GitHub. When a new version exists, OSD asks before updating, and it first copies `settings.json` and `license.lic` to a backup folder in your temporary folder.
