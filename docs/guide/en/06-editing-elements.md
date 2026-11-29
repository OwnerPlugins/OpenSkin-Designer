# 6. Editing elements

## Add an element

Select a screen, then:

| Command | Adds |
| --- | --- |
| **Add Label** | `<eLabel>` – fixed text or a colored rectangle |
| **Add Pixmap** | `<ePixmap>` – a fixed image |
| **Add Widget** | `<widget>` – content filled by the code (`name=` or `source=` + `render=`) |
| **Add Panel** | `<panel>` – a reusable group, or a reference to another screen |
| **Element → Add OpenATV Element** | Ready-made openATV elements |
| **Template** menu | Your own XML snippets from the `templates` folder |

### Templates

Put `.xml` files in the `templates` folder of OSD (the folder can be changed in Preferences). Each file appears in the **Template** menu; choosing it inserts its XML into the selected screen. Good uses: a clock, a progress bar, a list with your usual style.

## The Properties panel

Under the tree, the Properties panel lists the attributes of the selected element. Change a value and press Enter: the designer updates at once.

- **position** and **size**: numbers (`100,50`), or Enigma2 forms such as `center`, `e-20` (20 from the right/bottom edge), `fill`.
- **Colors**: a color name from `<colors>` or `#aarrggbb`.
- **Fonts**: `Name;size`, for example `Regular;24`.

### Autocomplete

Attribute names and values are offered from a list:

- With an image chosen in **Image Catalog**, the list is exactly what that image accepts: attribute names, renderer and converter names, accepted values (for example the `scrollbarMode` values differ between openATV and OpenPLi). The skin's own renderers and converters ([chapter 10](10-check-skin.md)) are offered too.
- Without an image, OSD uses its built-in openATV list, extended by a local `skin.py` if found.
- **Preferences → Show attribute list** and **Use full attribute list** control this list.

## Useful attributes

| Attribute | Example | Effect |
| --- | --- | --- |
| `shadowColor`, `shadowOffset` | `shadowColor="#00000000" shadowOffset="2,2"` | Text shadow |
| `wrap` | `wrap="ellipsis"` | Cut long text with … |
| `fontScale` | `fontScale="size;30"` | Override the font size |
| `lineHeight` | `lineHeight="1.8"` | Line spacing |
| `entryFontScale` | `entryFontScale="size;30"` | Font size of list entries |
| `separatorLineColor`, `separatorLineSize` | | Lines between list items |
| `sliderPixmap` | | Image for the slider thumb |

Not every image supports every attribute: [Check Skin Against Image](10-check-skin.md) tells you which ones the chosen image does not know.

## The Convert wizard

Double-click a `<convert>` node to edit the converter type and its argument with a list of the values the converter accepts.
