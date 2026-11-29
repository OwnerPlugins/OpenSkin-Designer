# 13. Color Buttons *(premium)*

The red, green, yellow and blue buttons appear in most screens. **Tools → Color Buttons...** defines their look once and writes it into the screens.

## Why OSD has to be careful

The code of each screen creates the buttons in different ways:

| Created in the code as | Must be written in the skin as |
| --- | --- |
| StaticText | `<widget source="key_red" render="Label" .../>` |
| Label or Button | `<widget name="key_red" .../>` |

The wrong form stops the screen. OSD reads the right form for each screen from the image catalog, and writes only the buttons that screen's code creates.

## Steps

1. Choose the image in the Image Catalog.
2. Select a screen in the tree (or not, to work on all screens).
3. **Tools → Color Buttons...**.
4. Choose the **style**:
    - **Filled**: the text on the color;
    - **Color bar under the text**;
    - **Icon + text**: the icon file uses `{color}`, for example `buttons/{color}.png` becomes `buttons/red.png`;
    - **Colored text only**.
5. Set **width**, **height**, **space between**, **left** and **bottom margin**, **bar height**, **icon size** and **font** (`Regular;24`). The preview uses the skin's colors.
6. Choose **where**: the selected screen, or all screens whose code has color buttons.
7. Keep **Remove the key_red ... key_blue widgets already in those screens** ticked, otherwise buttons are doubled.
8. Press **Write the buttons**.

**Save style** keeps the style in `osd_buttons.json`.

## Good to know

- The generated elements sit between two comments, `<!-- osd:buttons begin -->` and `<!-- osd:buttons end -->`. Writing again replaces them and nothing else.
- The colors are role names (`key_red`, `key_text`, `key_back`): a color profile recolors the buttons.
- Screens that use a `<panel>` for their buttons (Aglare does) would get doubled buttons: OSD tells you how many screens use panels, check them.
- Undo takes the whole operation back in one step.
