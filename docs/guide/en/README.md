# OpenSkin Designer – User Guide

OpenSkin Designer (OSD) is a Windows editor for Enigma2 skins. You see every screen of a skin as it will look on the receiver, change it with the mouse or in XML, and check it against the image (openATV, OpenPLi, OpenViX, ...) it is made for.

OpenSkin Designer is developed and maintained by **Lululla**, who wrote most of the program, on the base of e2skinner by schischu65. This guide covers version **5.2.0.0**. You do not need to be a skinner: each chapter starts with what the feature is for, then gives the steps.

## Contents

1. [Getting started](01-getting-started.md) – install, first start, language, free and premium
2. [The main window](02-main-window.md) – tree, designer, Code tab, properties
3. [Opening, creating and saving skins](03-skins-and-files.md) – folders, includes, other XML files, backups
4. [The skin tree](04-skin-tree.md) – screens, panels, includes, search, sort, drag and drop, undo
5. [The designer](05-designer.md) – zoom, rulers, grid, markers, conditional widgets, units
6. [Editing elements](06-editing-elements.md) – labels, pixmaps, widgets, panels, templates, properties
7. [The Code tab](07-code-tab.md) – XML editor, search, applying changes, resolution warning
8. [Colors, fonts and window styles](08-colors-fonts-windowstyles.md) – the classic editors, transparency
9. [Image Catalog](09-image-catalog.md) – choose the image, download catalogs, suggest a new image
10. [Checking a skin](10-check-skin.md) – errors, warnings, hints, skin components
11. [Screen Coverage](11-screen-coverage.md) *(premium)* – what is missing, skeletons, Add to skin
12. [Color Profiles](12-color-profiles.md) *(premium)* – palette, roles, profiles, migrating a skin
13. [Color Buttons](13-color-buttons.md) *(premium)* – one button style for every screen
14. [Working with the receiver](14-receiver.md) – FTP, Telnet, import and export
15. [Converting a skin](15-converter.md) – HD, FHD, WQHD, UHD
16. [Preferences](16-preferences.md) – every setting explained
17. [Keyboard shortcuts](17-shortcuts.md)
18. [Troubleshooting](18-troubleshooting.md)
19. [For maintainers](19-maintainers.md) – catalogs, translations, guide, build
20. [Changelog](20-changelog.md)

## Free and premium at a glance

| Feature | Free | Premium |
| --- | --- | --- |
| Designer, tree, Code tab, colors, fonts, window styles | Yes | Yes |
| Image Catalog, autocomplete for the chosen image | Yes | Yes |
| Check Skin Against Image, skin components | Yes | Yes |
| Drag and drop of screens, undo | Yes | Yes |
| Screen Coverage, skeletons, Add to skin | – | Yes |
| Color Profiles, migrating colors to roles | – | Yes |
| Color Buttons | – | Yes |
| Telnet, import and export to the receiver, Skin Information, Skin Converter | – | Yes |

## A word on terms

- **Skin**: the folder with `skin.xml`, its include files, images and fonts.
- **Screen**: one `<screen>` of the skin, for example `InfoBar` or `ChannelSelection`.
- **Image**: the Enigma2 distribution on the receiver (openATV, OpenPLi, ...). Each image has slightly different screens, widgets and attributes.
- **Include**: an XML file loaded by `skin.xml` with `<include filename="..."/>`.

## Credits

- **Lululla** – author and maintainer of OpenSkin Designer (mod by Lululla), most of the program and its features.
- **schischu65** – e2skinner, the original base of the program.
- Open-store.net – original OpenSkin Designer (© 2014).
- The Enigma2 teams (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA) – the public sources the catalogs are built from.
- The users of Linuxsat-support.com – tests and feedback.
