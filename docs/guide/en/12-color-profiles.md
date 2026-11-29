# 12. Color Profiles *(premium)*

Color Profiles let you decide the colors of the whole skin in one place, and switch between versions (Dark, Light, Blue...) without touching the screens.

## Three ideas

| | What it is | Example |
| --- | --- | --- |
| **Palette** | Named colors | `grey950 = #10151b23`, `blue500 = #001e88e5` |
| **Roles** | What a color is for | Screen background, Text, Selected row, Red button... |
| **Profiles** | Which color each role gets | Dark: Background = grey950; Light: Background = grey100 |

The screens use the **role names** (`foregroundColor="Foreground"`), so changing profile changes the whole skin.

## Open and edit

1. Open the skin, then **Tools → Color Profiles...**.
2. Choose the profile at the top (Dark and Light to start with), or **New**, **Copy**, **Rename**, **Delete**.
3. **Palette** (left): **Add**, **Edit** (or double-click), **Remove**. **From the skin** brings in all colors of the skin's `<colors>`.
4. **Roles** (right): select a role and choose its color:
    - **From the palette**: one of the palette colors;
    - **By hand**: type `#aarrggbb` or press **Pick...**, and set the transparency (0 = opaque).
5. **Save** keeps the profiles in `osd_colors.json` next to `skin.xml`.

## Roles

| Group | Roles (color name written in the skin) |
| --- | --- |
| Screen | Background, Foreground, ForegroundSecondary, TitleForeground, TitleBackground |
| List | ListBackground, ListForeground, ListSelectedBackground, ListSelectedForeground, ListMarkedBackground, ListMarkedForeground |
| Lines | Border, ScrollbarForeground, ScrollbarBackground |
| Buttons | key_red, key_green, key_yellow, key_blue, key_text, key_back |
| Status | StatusOk, StatusWarning, StatusError |

## Apply to skin

**Apply to skin** writes the selected profile:

- one `<color name="<role>" value="..."/>` per role in `<colors>`;
- the window style colors pointed at the roles, with the names of the chosen image (new names on openATV, old names elsewhere; on openATV old names that would clash are removed).

Before overwriting colors that already exist with another value, OSD lists them and asks. Undo takes the whole operation back in one step. Save the skin to keep it.

## Use roles in an existing skin

An existing skin (for example Aglare) uses its own names (`black1`, `white1`, `#101010`) in the screens, so a profile alone changes nothing there. **Use roles in screens...** migrates it:

1. The window lists every color the screens use, how often, and the attribute it appears in most.
2. OSD proposes a role for the most likely ones (the most used `backgroundColor` → Background, `foregroundColorSelected` → Selected row text...). Change them: select one or more colors and choose the role below. **(leave as is)** keeps a color.
3. A yellow note warns when two different colors get the same role (they will look the same).
4. **Replace in the screens**:
    - the profile takes the current values for the chosen roles, so the skin looks the same;
    - the role colors are written;
    - the screens get the role names.

From then on, changing a role's color and pressing **Apply to skin** recolors every screen that used it. Gradients and color lists (`foregroundColors="a,b"`) are not changed. Undo takes it all back in one step.

Tip: try it on a copy of the skin first.
