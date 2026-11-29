# 20. Changelog

## 5.2.0.0 – by Lululla

**New**

- Image Catalog: choose the image the skin is made for (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA). Catalogs are built from the teams' GitHub sources and downloaded with Download / Update.
- Autocomplete and value lists follow the chosen image.
- Check Skin Against Image: errors, warnings and hints; double-click goes to the element.
- Skin components: the skin's own renderers and converters from local folders or from the receiver (FTP), several folders together.
- Screen Coverage *(premium)*: which screens of the image the skin defines; skeletons and Add to skin.
- Color Profiles *(premium)*: palette, roles and profiles; Apply to skin writes `<colors>` and the window style for the image; Use roles in screens migrates existing colors.
- Color Buttons *(premium)*: one button style written into the screens in the form each screen's code needs.
- Drag and drop of screens in the tree; Move Up / Down also inside includes, with Undo.
- Suggest an image: opens a ready-made request on GitHub.
- User guide (this document) online and as PDF from the **?** menu.

**Fixed**

- New screen is never created inside another screen; inside an include it is added in memory, with Undo.
- Undo no longer reloads includes from disk: unsaved include edits are kept.
- One-step Undo for Apply to skin, Use roles in screens and Write the buttons; after Undo the same screen is selected and redrawn.
- Warning when a pasted screen is bigger than the skin resolution; Save / Continue / Cancel prompt for unsaved changes.
- Translations for texts with new lines.

## 5.1.1.6 – by Lululla

- Background fallback: solid dark background when the background image is missing.
- Border paths: also looked up in `./skins/skin_default/screens/`.
- Missing or corrupt images no longer stop the drawing.
- Empty border names are skipped.

## 5.1.1.5 – by Lululla

- The tree rebuilds after XML changes in the Code tab.
- Include file editing: the tree rebuilds after saving include files, keeping the selection.

Older versions, back to e2skinner by schischu65 (2009): see the [repository README](../../../README.md#changelog).
