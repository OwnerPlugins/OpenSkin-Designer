# 9. Image Catalog

Every Enigma2 image (openATV, OpenPLi, ...) has its own list of screens, widgets, renderers, converters and skin attributes. A **catalog** is that list, read from the image's source code on GitHub. With a catalog, OSD knows what the receiver will accept.

## Choose the image

1. Open **Tools → Image Catalog...**.
2. The first time, press **Download / Update**: the catalogs are saved in the `catalogs` folder of OSD.
3. Choose the image in the list and press **OK**.

The choice is remembered. Choose **(none – use local Enigma2 sources)** to go back to the built-in lists.

Available images:

| Image | Sources |
| --- | --- |
| openATV | openatv/enigma2 + oe-alliance-plugins |
| OpenPLi | OpenPLi/enigma2 + enigma2-plugins |
| OpenViX | OpenViX/enigma2 |
| OpenBH | BlackHole/enigma2 |
| teamBlue | teamblue-e2/enigma2 |
| HD Satelit | monea-software/hdsatelit-enigma2 |
| OpenSPA | OpenSPA/dvbapp2 |

The catalogs are rebuilt automatically on GitHub twice a month. Press **Download / Update** now and then to get the new ones.

## What the catalog changes

| Where | With a catalog |
| --- | --- |
| Autocomplete | Only the attributes, renderers, converters and values of that image |
| Check Skin Against Image | Errors and warnings for that image ([chapter 10](10-check-skin.md)) |
| Screen Coverage | Which screens of that image the skin defines ([chapter 11](11-screen-coverage.md)) |
| Color Profiles | Window style color names of that image ([chapter 12](12-color-profiles.md)) |
| Color Buttons | The right form of each button for each screen ([chapter 13](13-color-buttons.md)) |

## Catalogs address

The **Catalogs address** box holds the web address the catalogs come from. Leave the proposed one unless you publish your own catalogs.

## Suggest an image

An image is missing?

1. Press **Suggest an image...**.
2. Fill in the name, the GitHub repository, the branch and, if the enigma2 sources are in a subfolder, its name. You can paste a link like `https://github.com/OpenSPA/dvbapp2/tree/master/lib/python/Screens`: branch and subfolder are filled in for you.
3. Press **Open the request**: a request opens on GitHub in your browser, ready to send.

The maintainer adds the image and the next catalog build publishes it for everyone.

> Why not read the catalog from the receiver? Receivers usually have only compiled Python files (`.pyc`), which cannot be read. The team sources on GitHub can.
