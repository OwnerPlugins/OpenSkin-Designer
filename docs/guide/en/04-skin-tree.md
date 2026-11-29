# 4. The skin tree

The tree on the left shows the skin as it is in the files: the root `skin`, then comments, `colors`, `fonts`, `windowstyle`, the screens, and each include with its own screens.

| Icon / text | Meaning |
| --- | --- |
| `screen - InfoBar` | A screen; its widgets are below it |
| `include : skin_templates.xml` | An include file; its screens are below it |
| `#comment ...` | An XML comment |
| `colors`, `fonts`, `parameters` | Skin sections |

Click a node to select it: the designer draws its screen, the Properties panel shows its attributes, the Code tab shows its XML. Double-click:

- a **color** or **font** node opens the Colors or Fonts editor;
- a **convert** node opens the Convert wizard;
- a **widget** or **screen** switches to the Code tab.

## Search

Type in the **Search...** box above the tree to show only the nodes whose text matches. Clear the box to see the whole tree again.

## Add screens and panels

- **Add Screen** (or **Element → Screen**) creates `NewScreen` at the size of the skin.
- The new screen goes into the file you are working in: in the root of `skin.xml` when the `skin` row (or one of its screens) is selected, in an include when the include (or one of its screens) is selected. A screen is never created inside another screen.
- Rename it in the Properties panel (`name`).

## Move screens

**Drag and drop:**

1. Press the mouse on a screen and drag it.
2. The row it would land on is highlighted.
    - Drop **on another screen**: it goes just before that screen.
    - Drop **on the `skin` row or on an include**: it goes to the end of that file.
    - Drop on a widget: it counts as the widget's screen.
3. Where a drop is not allowed, the cursor shows a "no" sign.

A screen can move between `skin.xml` and an include, or between includes. If the target file already has a screen with the same name, OSD does not move it and tells you.

**Move Up / Move Down** move the selected screen one place, in the root or inside an include.

## Sort

- **Sort Screens** with the `skin` row selected sorts the screens of `skin.xml`; with an include selected, the screens of that include; with a screen selected, its child elements that have a name.
- **Sort → Case sensitive / Case insensitive** chooses how names are compared.
- **Sort → Restore original** puts back the order the screens had when the skin was opened.

## Delete

Select an element and press **Delete** (or **Delete Element**). With **Settings → Experimental delete mode** the tree shows check boxes: tick several elements and press **Delete** to remove them all at once.

## Undo and Redo

**Ctrl+Z** (Undo) and **Ctrl+Y** (Redo) work for moves, resizes, property changes, additions, deletions, drag and drop between files, and the big premium operations (Apply to skin, Use roles in screens, Write the buttons), which count as one step each.

After one of those big operations the tree is rebuilt: the same screen is selected again, and the changes made *before* it can no longer be undone one by one.
