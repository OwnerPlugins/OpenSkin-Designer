# 8. Farben, Schriften und Window Styles

## Farben (Settings → Colors)

Der Farb-Editor listet die `<colors>` von `skin.xml`:

- **Add**: Name + Wert; der Name darf noch nicht existieren.
- **Change**: aktualisiert die gewählte Farbe.
- **Rename**: benennt die Farbe um; OSD kann den Namen im Skin ersetzen.
- **Remove**: löscht die Farbe.
- **Palette**: wählt die Farbe im Windows-Farbwähler.
- Die Felder und Regler Rot / Grün / Blau / Alpha stellen den Wert ein.

### Transparenz in Enigma2

Enigma2-Farben werden `#aarrggbb` geschrieben, wobei **aa die Transparenz** ist: `00` ist deckend und `FF` völlig durchsichtig. Das ist das Gegenteil von Grafikprogrammen.

| Wert | Ergebnis |
| --- | --- |
| `#00ffffff` | Weiß, deckend |
| `#80000000` | Schwarz, halb durchsichtig |
| `#ff000000` | Unsichtbar |

Sechs Stellen (`#rrggbb`) bedeuten deckend.

**Preferences → Add undefined color with '#'** fügt von Hand geschriebene Farben der Liste hinzu; **Do not replace colors beginning with '#'** lässt sie, wie sie sind. **Fallback color** wird verwendet, wenn ein Farbname nicht definiert ist.

Für Farben, die sich gemeinsam ändern (eine dunkle und eine helle Version des Skins), siehe [Color Profiles](12-color-profiles.md).

## Farbverläufe

Ein Verlauf wird als `Start[,Mitte],Ende,Richtung[,alphaBlend]` geschrieben, mit Farbnamen oder `#aarrggbb`-Werten, zum Beispiel `backgroundGradient="#00111318,#00090b0f,vertical"`.

Ein Verlauf kann in `<colors>` auch einen Namen bekommen und über diesen Namen verwendet werden:

```xml
<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>
...
<eLabel position="60,60" size="860,420" backgroundColor="FullNightPanel"/>
```

Der Designer zeichnet benannte Verläufe auf Labels, Slidern, Fortschrittsbalken und Listboxen, mit 2 oder 3 Farben; ein Name darf auf einen anderen benannten Verlauf zeigen. `alphaBlend` wird akzeptiert (die Vorschau simuliert die Überblendung nicht). Transparente Teile eines Verlaufs, etwa `transparent,surface,vertical`, erscheinen transparent, wenn **Alpha** in der Designer-Leiste aktiv ist, und dunkel, wenn es aus ist. Wo nur eine Vollfarbe gezeichnet werden kann (Hintergrund von Screens und Widgets), wird die erste Farbe gezeigt. Auch Screen-Hintergründe werden als Verlauf gezeichnet.

## Schriften (Settings → Fonts)

Der Schrift-Editor listet die `<fonts>` des Skins: Schriftdatei, Name und Skalierung. OSD sucht Schriftdateien in seinem Ordner `fonts`; auch absolute Receiver-Pfade (`/usr/share/fonts/...`) werden dort gesucht, und kleine Unterschiede in Dateinamen (Groß-/Kleinschreibung, `_`, `-`) werden toleriert. **Preferences → Fallback font** wird verwendet, wenn eine Schrift fehlt. Liberation Sans liegt OSD bei und wird verwendet, wenn eine Schriftdatei fehlt; die Statusleiste nennt die fehlenden Dateien. Eine hier geänderte Schrift wird in der Datei gespeichert, die sie festlegt (`skin.xml` oder ein Include).

## Window Styles (Settings → WindowStyles)

Der Window Style zeichnet Rahmen und Titel der Screens, die einen haben, und liefert die Farben der Menüs und Listen, die das Image selbst zeichnet (`Background`, `LabelForeground`, `ListboxSelectedBackground`...). Hier bearbeiten Sie Rahmen, Titelschrift und Farben.

Die Namen unterscheiden sich je nach Image: openATV nutzt neue Namen (`Foreground`, `ListboxBackgroundSelected`), OpenPLi, OpenViX, OpenBH und teamBlue die alten (`LabelForeground`, `ListboxSelectedBackground`). Color Profiles schreiben die richtigen Namen für das gewählte Image.

## Auflösung (Settings → Resolution)

Zeigt und ändert die `<output>`-Auflösung des Skins. Hat der Skin keinen `<output>`-Abschnitt, legt OSD ihn an. Die Auflösung wird aus `<output id="0">` gelesen, auch wenn es in einem Include steht; andere Ausgaben (Frontdisplay) werden ignoriert.
