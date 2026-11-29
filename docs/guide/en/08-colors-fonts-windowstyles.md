# 8. Colors, fonts and window styles

## Colors (Settings → Colors)

The Colors editor lists the `<colors>` of `skin.xml`:

- **Add**: name + value; the name may not exist yet.
- **Change**: update the selected color.
- **Rename**: rename the color; OSD can replace the name in the skin.
- **Remove**: delete the color.
- **Palette**: pick the color in the Windows color picker.
- Red / Green / Blue / Alpha boxes and sliders set the value.

### Transparency in Enigma2

Enigma2 colors are written `#aarrggbb`, where **aa is the transparency**: `00` is opaque and `FF` is fully transparent. This is the opposite of graphics programs.

| Value | Result |
| --- | --- |
| `#00ffffff` | White, opaque |
| `#80000000` | Black, half transparent |
| `#ff000000` | Invisible |

Six digits (`#rrggbb`) mean opaque.

**Preferences → Add undefined color with '#'** adds colors written by hand to the list; **Do not replace colors beginning with '#'** leaves them as they are. **Fallback color** is used when a color name is not defined.

For colors that change together (a dark and a light version of the skin), see [Color Profiles](12-color-profiles.md).

## Fonts (Settings → Fonts)

The Fonts editor lists the `<fonts>` of the skin: the font file, its name and scale. OSD looks for font files in its `fonts` folder; absolute receiver paths (`/usr/share/fonts/...`) are mapped there too, and small differences in file names (case, `_`, `-`) are tolerated. **Preferences → Fallback font** is used when a font is missing.

## Window styles (Settings → WindowStyles)

The window style draws the frame and title of screens that have one, and gives the colors of menus and lists drawn by the image itself (`Background`, `LabelForeground`, `ListboxSelectedBackground`...). Edit its borders, title font and colors here.

Names differ between images: openATV uses new names (`Foreground`, `ListboxBackgroundSelected`), OpenPLi, OpenViX, OpenBH and teamBlue the old ones (`LabelForeground`, `ListboxSelectedBackground`). Color Profiles write the right names for the chosen image.

## Resolution (Settings → Resolution)

Shows and changes the `<output>` resolution of the skin. If the skin has no `<output>` section, OSD creates it.
