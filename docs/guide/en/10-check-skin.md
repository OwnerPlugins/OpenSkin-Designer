# 10. Checking a skin

**Tools → Check Skin Against Image...** reads the whole skin (main file and includes, with unsaved changes) and lists what the chosen image will not accept. It changes nothing.

## Read the list

| Type | Meaning | What to do |
| --- | --- | --- |
| **Error** | A renderer or converter that does not exist on the image: the screen will not open | Fix it, unless a plugin installs it |
| **Warning** | An attribute the image does not know: it may be ignored or stop the screen | Look at it: often a typo or an attribute of another image |
| **Hint** | An old attribute name, or colors written by hand | Optional clean-up |

- **Double-click** a row (or **Go to element**) to select that element in the tree and the designer.
- The window stays open while you fix the skin; run the check again when done.
- **Copy list** copies the whole list as text.
- **Save as text...** saves the list to a `.txt` file (tab separated: it opens in Notepad and in Excel).
- Hover over a row to read the full message.

Hints are grouped: "*'alphatest' is an old name: use 'alphaTest'*" appears once per file with a count.

## Colors and fonts

Enigma2 reads `<colors>` and `<fonts>` from the root of `skin.xml` **and of every included file**, so a color defined in an include works in every screen. The check collects all of them, adds the names the image defines itself (for example `key_red`, and the colors and fonts of the image's default skins), and reports:

- a **color** used in an attribute (`foregroundColor`, `backgroundColor`, gradients, window style) but never defined: Enigma2 stops with a skin error;
- a **font** or alias used in `font="Name;size"` but never defined: the text is not shown or the skin does not load;
- a `<colors>` or `<fonts>` block placed **inside a screen**: Enigma2 ignores it, move it to the root of `skin.xml` or of an include.

When the catalog does not know the default skin of the image (OpenViX, OpenBH keep it in another repository) these lines are warnings, with the note *It may come from the default skin of the image*.

## Skin components

Many skins install their **own** renderers and converters, for example Aglare (`AglarePosterX`, `AglareServName2`...). They are not in the image catalog, so the check would call them missing. Tell OSD where they are:

1. In the check window press **Skin components...**.
2. Add one or more folders:
    - **Add folder...**: the skin package (`enigma2-plugin-skins-aglare`), its `usr\lib\enigma2\python\Components` folder, or directly `Converter` / `Renderer`. OSD finds the right folder.
    - **Download from the box**: copies `Components/Converter` and `Components/Renderer` from the receiver with the FTP settings of OSD. The copy goes to the `skin_components` folder of OSD, never into the skin.
3. The check runs again.

Folders are remembered per skin and used together: for example the copy from the box plus the skin package plus a plugin package. The skin's components are also offered by autocomplete, and the attributes their renderers read no longer give warnings.

### Example: Aglare on openATV

| Situation | Errors | Warnings |
| --- | --- | --- |
| Without skin components | 357 | 357 |
| With the copy from the box | 45 | 322 |
| Plus the Aglare package | 21 | 322 |

The 21 errors left come from plugins (`BP_PKT`, `FNCpuUge`, `EGPosterVod`...): if those plugins are not installed, those screens really will not open.
