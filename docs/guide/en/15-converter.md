# 15. Converting a skin *(premium)*

**Tools → Convert Skin...** makes a copy of the skin at another resolution: HD 1280x720, FHD 1920x1080, WQHD 2560x1440 or UHD 3840x2160.

## Steps

1. Open the skin.
2. **Tools → Convert Skin...**.
3. Choose the **target resolution** and give the converted skin a name.
4. Tick **Rescale images** to resize PNG, JPG, BMP and GIF images too.
5. Choose the **files to convert**: all XML files of the skin folder are listed; `skin.xml` is always converted. With no file ticked, all files are converted.
6. Start. The status bar shows the step, the file and the progress; **Cancel** stops at any time.

The conversion: copies the skin files → converts `skin.xml` → converts the selected includes → rescales the images. The converted skin opens when done.

## Rules and categories

What is scaled is decided by **rules**, grouped in **categories** (Fonts, Borders, Corner radius, ...).

- Tick or untick a **category** to switch all its rules on or off.
- **Add Category** / **Edit Category** / **Remove Category**: your own categories (the default ones are protected).
- **Add Rule**: name, XML attribute and **scale mode**. **Edit Rule** / **Remove Rule** work on your own rules.
- **Select All** / **Deselect All** switch every rule.

Example: a rule for the attribute `itemHeight` with the vertical scale mode makes list rows taller when going from HD to FHD.
