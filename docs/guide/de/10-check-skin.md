# 10. Einen Skin prüfen

**Tools → Check Skin Against Image...** liest den ganzen Skin (Hauptdatei und Includes, mit ungespeicherten Änderungen) und listet, was das gewählte Image nicht akzeptiert. Es ändert nichts.

## Die Liste lesen

| Typ | Bedeutung | Was tun |
| --- | --- | --- |
| **Error** | Ein Renderer oder Converter, den es im Image nicht gibt: Der Screen öffnet sich nicht | Korrigieren, außer ein Plugin installiert ihn |
| **Warning** | Ein Attribut, das das Image nicht kennt: Es wird vielleicht ignoriert oder stoppt den Screen | Ansehen: oft ein Tippfehler oder ein Attribut eines anderen Images |
| **Hint** | Ein alter Attributname oder von Hand geschriebene Farben | Freiwilliges Aufräumen |

- **Doppelklick** auf eine Zeile (oder **Go to element**) wählt dieses Element im Baum und im Designer.
- Das Fenster bleibt offen, während Sie den Skin korrigieren; prüfen Sie danach erneut.
- **Copy list** kopiert die ganze Liste als Text.
- **Save as text...** speichert die Liste in einer `.txt`-Datei (tabulatorgetrennt: sie öffnet sich im Editor und in Excel).
- Fahren Sie mit der Maus über eine Zeile, um die ganze Meldung zu lesen.

Hinweise werden gruppiert: „*'alphatest' is an old name: use 'alphaTest'*" erscheint einmal pro Datei, mit Anzahl.

## Farben und Schriften

Enigma2 liest `<colors>` und `<fonts>` aus der Wurzel von `skin.xml` **und jeder eingebundenen Datei**: Eine in einem Include definierte Farbe gilt also in allen Screens. Die Prüfung sammelt alle, ergänzt die Namen, die das Image selbst definiert (zum Beispiel `key_red` sowie die Farben und Schriften der Standard-Skins des Images), und meldet:

- eine **Farbe**, die in einem Attribut verwendet wird (`foregroundColor`, `backgroundColor`, Verläufe, Window Style), aber nie definiert ist: Enigma2 stoppt mit einem Skin-Fehler;
- eine **Schrift** oder einen Alias in `font="Name;Größe"`, der nie definiert ist: Der Text wird nicht angezeigt oder der Skin lädt nicht;
- einen `<colors>`- oder `<fonts>`-Block **innerhalb eines Screens**: Enigma2 ignoriert ihn, verschieben Sie ihn in die Wurzel von `skin.xml` oder eines Includes.

Wenn der Katalog den Standard-Skin des Images nicht kennt (OpenViX und OpenBH haben ihn in einem anderen Repository), sind diese Zeilen Warnungen mit dem Hinweis *It may come from the default skin of the image*.

## Skin-Komponenten

Viele Skins installieren **eigene** Renderer und Converter, zum Beispiel Aglare (`AglarePosterX`, `AglareServName2`...). Sie stehen nicht im Image-Katalog, also würde die Prüfung sie als fehlend melden. Sagen Sie OSD, wo sie sind:

1. Drücken Sie im Prüffenster **Skin components...**.
2. Fügen Sie einen oder mehrere Ordner hinzu:
    - **Add folder...**: das Skin-Paket (`enigma2-plugin-skins-aglare`), dessen Ordner `usr\lib\enigma2\python\Components` oder direkt `Converter` / `Renderer`. OSD findet den richtigen Ordner.
    - **Download from the box**: kopiert `Components/Converter` und `Components/Renderer` vom Receiver mit den FTP-Einstellungen von OSD. Die Kopie kommt in den Ordner `skin_components` von OSD, nie in den Skin.
3. Die Prüfung läuft erneut.

Die Ordner werden pro Skin gemerkt und zusammen verwendet: zum Beispiel die Kopie vom Receiver plus das Skin-Paket plus ein Plugin-Paket. Die Skin-Komponenten bietet auch die Autovervollständigung an, und die Attribute, die ihre Renderer lesen, ergeben keine Warnungen mehr.

### Beispiel: Aglare unter openATV

| Situation | Fehler | Warnungen |
| --- | --- | --- |
| Ohne Skin-Komponenten | 357 | 357 |
| Mit der Kopie vom Receiver | 45 | 322 |
| Plus das Aglare-Paket | 21 | 322 |

Die 21 verbleibenden Fehler stammen von Plugins (`BP_PKT`, `FNCpuUge`, `EGPosterVod`...): Sind diese Plugins nicht installiert, öffnen sich diese Screens wirklich nicht.
