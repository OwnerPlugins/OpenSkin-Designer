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

## Gradients

A gradient is written as `start[,middle],end,direction[,alphaBlend]`, with color names or `#aarrggbb` values, for example `backgroundGradient="#00111318,#00090b0f,vertical"`.

A gradient can also get a name in `<colors>` and be used by that name:

```xml
<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>
...
<eLabel position="60,60" size="860,420" backgroundColor="FullNightPanel"/>
```

The designer draws named gradients on labels, sliders, progress bars and listboxes, with 2 or 3 colors; a name may point to another named gradient. `alphaBlend` is accepted (the preview does not simulate the blending). Transparent parts of a gradient, such as `transparent,surface,vertical`, are shown as transparent when **Alpha** is on in the designer toolbar, and dark when it is off. Where only a plain color can be drawn (screen and widget backgrounds), the first color is shown. Screen backgrounds are drawn as gradients too.

## Fonts (Settings → Fonts)

The Fonts editor lists the `<fonts>` of the skin: the font file, its name and scale. OSD looks for font files in its `fonts` folder; absolute receiver paths (`/usr/share/fonts/...`) are mapped there too, and small differences in file names (case, `_`, `-`) are tolerated. **Preferences → Fallback font** is used when a font is missing. Liberation Sans ships with OSD and is used when a font file is missing; the status bar lists the missing files. A font changed here is saved in the file that defines it (`skin.xml` or an include).

## Window styles (Settings → WindowStyles)

The window style draws the frame and title of screens that have one, and gives the colors of menus and lists drawn by the image itself (`Background`, `LabelForeground`, `ListboxSelectedBackground`...). Edit its borders, title font and colors here.

Names differ between images: openATV uses new names (`Foreground`, `ListboxBackgroundSelected`), OpenPLi, OpenViX, OpenBH and teamBlue the old ones (`LabelForeground`, `ListboxSelectedBackground`). Color Profiles write the right names for the chosen image.

## Resolution (Settings → Resolution)

Shows and changes the `<output>` resolution of the skin. If the skin has no `<output>` section, OSD creates it. The resolution is read from `<output id="0">` also when it is in an include; other outputs (front display) are ignored.
