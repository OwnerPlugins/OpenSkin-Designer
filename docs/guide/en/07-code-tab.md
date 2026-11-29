# 7. The Code tab

The **Code** tab shows the XML of the selected element in an editor with highlighting, line numbers and folding.

## Edit and apply

1. Select an element in the tree; its XML appears in the Code tab.
2. Edit the XML.
3. Press **Sync** to apply it. The tree and the designer update.

If you select another node with unapplied changes, OSD asks first (option **Show notification of unsaved changes in editor** in Preferences).

**Edit Root** shows the whole file with every screen folded: useful to paste a block between screens or to see the structure.

## Search

Type in the **Search...** box above the editor to find text in the code.

## Folding

The fold buttons open or close all blocks, or only the elements inside screens.

## Pasting screens from another skin

When you paste a screen that is bigger than the skin (for example an FHD screen into an HD skin), OSD warns you with the screen name and its size. The screen is applied anyway, but parts of it will be outside the visible area. Use **Tools → Convert Skin** ([chapter 15](15-converter.md)) to scale whole skins.

Screens that declare their own `resolution="..."` (openATV) are checked against it.

## Word wrap

**Preferences → Word Wrap** wraps long lines in the editor.
