# 20. Changelog

## 5.2.2.7 – by Lululla

**New**

- Grids and horizontal lists drawn as tiles (`listOrientation` `grid/orGrid`, `horizontal/orHorizontal`): `itemWidth`, `itemHeight`, `itemSpacing`, `itemSpacingX/Y`; before, they were drawn as vertical lists.
- Selected tile enlarged with `selectionZoom` (openATV "20" = +20 %, OpenViX/OpenBH "115" = 115 %).
- OpenViX/OpenBH carousel: `carousel`, `carouselFocus`, `carouselZoom`, `carouselCenterWidth/Height`, empty slots without `enableWrapAround`, horizontal and vertical.
- OpenViX/OpenBH list headers: a sample header row with `headerHeight`, `headerBackgroundColor`, `headerForegroundColor`, `headerFont`, `headerHalign/Valign`, `headerTextOffset` and the header line (bottom, top, split, none).
- OpenPLi/teamBlue: foreground/background NotCrypted, Crypted, Encrypted colours.
- HDSatelit: `selectionBackgroundColor/selectionForegroundColor` and a frame around the selected row (`itemBorderWidthSelected/ColorSelected`).
- All 7 images (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, OpenSPA, HDSatelit): 0 missing attributes and 0 unknown values in the catalogs.

**Fixed**

- Conditional widgets, Default mode: Invert of `ConditionalShowHide` was ignored ("Encrypted" and "Free to air" overlapped).
- The placeholder text of a widget without sample text (e.g. `session.Event_Now`) is drawn on one line instead of wrapping in small widgets.
- Lists: the selected row takes its background and text colour from the skin (before, only from the property grid: yellow text).
- The updater reads `version.txt` and the zip directly from OwnerPlugins/OpenSkin-Designer.

## 5.2.2.6 – by Lululla

**Fixed**

- Screens inside included files can be edited again: changes from the Code tab, moving widgets, property changes and Undo are applied and saved in the included file (before, nothing was saved and the designer showed only the background).
- Applying the Code tab on an include node updates the included file and keeps the `<include>` line in skin.xml.
- Lists with TemplatedMultiContent and no `itemHeight` attribute use the row height of the template ("itemHeight": 75 or "default": (75, [...])), as Enigma2 does.

## 5.2.2.5 – by Lululla

**New**

- Resolution read from included files (`<output id="0">`, as in MetrixHD `skin_base.xml`); front display outputs are ignored. **Convert Skin** updates the resolution in every file that defines it.
- Fonts read from every included file; changes are saved in the file that defines the font. Liberation Sans ships with OSD as preview substitute, and the status bar lists missing font files.
- Named gradient colors used as screen background are drawn as gradients.
- Conditional includes are marked **[?]** in the tree, with a tooltip.
- Includes are found also when the skin folder has another name (written in the log).
- Log in `%TEMP%\OpenSkinDesigner\log.txt`: **? → Log** sets the level (Off / Normal / Detailed) and opens the log or its folder. When the designer hangs, the log says which element was being drawn.
- openATV color bordersets: `<color pos="bpTop" color="..." thickness="..."/>` in `bsWindow` and `bsListboxEntry`.
- openATV circular Slider and Progress (`orCircular`, `orClockwise`, `orCounterClockwise`, `ringWidth`) and every bar orientation (`orHorizontal`, `orLeftToRight`, `orRightToLeft`, `orVertical`, `orTopToBottom`, `orBottomToTop`).
- Current and old attribute names are both read (`horizontalAlignment`/`halign`, `verticalAlignment`/`valign`, `alphaTest`/`alphatest`, `valueFont`/`secondFont`, `scrollbarForegroundColor`/`scrollbarSliderForegroundColor`...); the name in the file is kept when saving.
- Labels: `padding` (also `textPadding`/`textOffset`), `textBorderColor` + `textBorderWidth`, `tabWidth`. All widgets: `widgetBorderColor` + `widgetBorderWidth`.
- Lists: `backgroundColorEven` / `backgroundColorOdd` (`backgroundColorRows`), `spacing` + `spacingColor`, `backgroundGradientSelected`; `scrollbarMode` `showOnDemandShrink` and `showLeft...`.
- Pictures: every Enigma2 `scale` value and `alphaBlend`.

**Fixed**

- The designer no longer hangs with the wait cursor on screens with list borders of size 0 (e.g. BundesligaWQHD).
- The Slider no longer writes `orientation="vertical"`, which Enigma2 does not accept.
- Pictures without `scale` are no longer stretched: natural size, cut at the widget, as on the receiver.
- German and Italian translations completed.

## 5.2.2.4 – by Lululla

**Fixed**

- Colors defined in included files (also nested includes) are loaded: PLi-FullNight `theme.xml`, MetrixHD `skin_base.xml` (no more magenta backgrounds).

## 5.2.2.2 – by Lululla

**Fixed**

- Gradients on labels that are not transparent were covered by a black fill when the text was drawn; they are visible now.
- Alpha preview: the Enigma2 alpha is inverted (`00` = opaque, `FF` = transparent); with *Alpha* on, opaque colors were invisible and `transparent` was black.
- Gradient properties no longer raise errors with named gradients.
- Default label colors (white text, transparent background) follow the Enigma2 alpha.

## 5.2.2.0 – by Lululla

**New**

- Named gradients: a color in `<colors>` whose value is a gradient (`<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>`) is drawn as a gradient wherever a label, slider, progress bar or listbox uses its name. 2 or 3 colors; a gradient may point to another named gradient.
- Gradients with the `alphaBlend` option at the end are accepted.

**Fixed**

- A named gradient used where only a plain color can be drawn shows its first color instead of magenta.

## 5.2.1.0 – by Lululla

**New**

- Reload Skin on the Box: the skin reloads without restarting Enigma2, through the companion plugin OSD Skin Reload (installed by FTP on first use). On OpenViX and OpenBH the plugin restarts the GUI.
- Export: send only the new or changed files (listed, with a backup of the replaced ones) or the whole skin with backup.
- Export asks to save unsaved changes first, and stops if the code editor has changes not applied.
- Save as text in Check Skin Against Image and Screen Coverage.
- Skin check: colors and fonts not defined in `skin.xml` or in any include; `<colors>` / `<fonts>` inside a screen.
- Image catalogs list the colors and fonts of the image's default skins.

**Fixed**

- Export no longer fails with *Access denied* when Samba refuses to rename the folder; read-only files are overwritten too.
- Export warns when the open skin is already the one on the receiver share.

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
