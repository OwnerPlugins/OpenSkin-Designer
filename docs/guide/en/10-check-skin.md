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
- Hover over a row to read the full message.

Hints are grouped: "*'alphatest' is an old name: use 'alphaTest'*" appears once per file with a count.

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
