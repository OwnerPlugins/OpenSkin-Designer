# 9. Image Catalog

Jedes Enigma2-Image (openATV, OpenPLi, ...) hat seine eigene Liste von Screens, Widgets, Renderern, Convertern und Skin-Attributen. Ein **Katalog** ist diese Liste, gelesen aus dem Quellcode des Images auf GitHub. Mit einem Katalog weiß OSD, was der Receiver akzeptiert.

## Das Image wählen

1. Öffnen Sie **Tools → Image Catalog...**.
2. Beim ersten Mal drücken Sie **Download / Update**: Die Kataloge werden im Ordner `catalogs` von OSD gespeichert.
3. Wählen Sie das Image in der Liste und drücken Sie **OK**.

Die Wahl wird gemerkt. Wählen Sie **(none – use local Enigma2 sources)**, um zu den eingebauten Listen zurückzukehren.

Verfügbare Images:

| Image | Quellen |
| --- | --- |
| openATV | openatv/enigma2 + oe-alliance-plugins |
| OpenPLi | OpenPLi/enigma2 + enigma2-plugins |
| OpenViX | OpenViX/enigma2 |
| OpenBH | BlackHole/enigma2 |
| teamBlue | teamblue-e2/enigma2 |
| HD Satelit | monea-software/hdsatelit-enigma2 |
| OpenSPA | OpenSPA/dvbapp2 |

Die Kataloge werden auf GitHub zweimal im Monat automatisch neu erstellt. Drücken Sie ab und zu **Download / Update**, um die neuen zu holen.

## Was der Katalog ändert

| Wo | Mit einem Katalog |
| --- | --- |
| Autovervollständigung | Nur die Attribute, Renderer, Converter und Werte dieses Images |
| Check Skin Against Image | Fehler und Warnungen für dieses Image ([Kapitel 10](10-check-skin.md)) |
| Screen Coverage | Welche Screens dieses Images der Skin definiert ([Kapitel 11](11-screen-coverage.md)) |
| Color Profiles | Die Window-Style-Farbnamen dieses Images ([Kapitel 12](12-color-profiles.md)) |
| Color Buttons | Die richtige Form jeder Taste für jeden Screen ([Kapitel 13](13-color-buttons.md)) |

## Katalogadresse

Das Feld **Catalogs address** enthält die Webadresse, von der die Kataloge kommen. Behalten Sie die vorgeschlagene, außer Sie veröffentlichen eigene Kataloge.

## Ein Image vorschlagen

Ein Image fehlt?

1. Drücken Sie **Suggest an image...**.
2. Geben Sie Namen, GitHub-Repository, Branch und, falls die enigma2-Quellen in einem Unterordner liegen, dessen Namen ein. Sie können einen Link wie `https://github.com/OpenSPA/dvbapp2/tree/master/lib/python/Screens` einfügen: Branch und Unterordner werden automatisch ausgefüllt.
3. Drücken Sie **Open the request**: Im Browser öffnet sich eine fertige Anfrage auf GitHub.

Der Betreuer fügt das Image hinzu, und der nächste Katalog-Build veröffentlicht es für alle.

> Warum den Katalog nicht vom Receiver lesen? Receiver haben meist nur kompilierte Python-Dateien (`.pyc`), die sich nicht lesen lassen. Die Quellen der Teams auf GitHub schon.
