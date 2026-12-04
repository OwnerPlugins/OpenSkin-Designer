# 11. Screen Coverage *(premium)*

**Tools → Screen Coverage...** answers: *which screens of the image does my skin draw, and which ones would appear with the default look or with no skin at all?* It needs an image chosen in the Image Catalog.

## The summary

The top line gives the percentage of the image's screens the skin defines, and how many are done, use the image's default look, or have no skin at all.

## Filters

| Filter | Shows |
| --- | --- |
| To do | Screens not in the skin (default look + no skin) |
| No skin at all | Screens that would show with no graphics |
| Default look of the image | Screens that work but do not have your style |
| Done | Screens the skin defines |
| Not used | Screens in the skin that this image never looks up (helper screens, other images, plugins) |
| All | Everything |

**Include plugin screens** and **Include front panel (LCD) screens** add those screens to the count.

## States

- **Done**: the skin has a screen with one of the names the code looks up.
- **Default look**: the image has its own default skin for it.
- **No skin**: nothing at all.

A screen often has several names: enigma2 tries them in order (for example `ChannelSelection_PIG`, then `ChannelSelection`). The list shows them all, in that order.

## Skeletons and Add to skin

Select a screen to see a **skeleton** on the right: a `<screen>` with the right name, a size that fits your skin, and every widget the code expects, laid out in a simple grid, with the color buttons at the bottom.

- **Add to skin** puts it at the end of the skin root and selects it in the tree; the list moves to the next screen. You can press it several times in a row. Move the screen afterwards where you want it (drag and drop).
- **Copy skeleton** copies the XML, if you prefer to paste it yourself.
- **Save as text...** saves the whole result to a `.txt` file, screen by screen and grouped by state (missing, fallback, covered).

Undo removes an added screen.
