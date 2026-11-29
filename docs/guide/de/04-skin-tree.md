# 4. Der Skin-Baum

Der Baum links zeigt den Skin so, wie er in den Dateien steht: die Wurzel `skin`, dann Kommentare, `colors`, `fonts`, `windowstyle`, die Screens und jeden Include mit seinen Screens.

| Symbol / Text | Bedeutung |
| --- | --- |
| `screen - InfoBar` | Ein Screen; seine Widgets stehen darunter |
| `include : skin_templates.xml` | Eine Include-Datei; ihre Screens stehen darunter |
| `#comment ...` | Ein XML-Kommentar |
| `colors`, `fonts`, `parameters` | Abschnitte des Skins |

Klicken Sie auf einen Knoten, um ihn zu wählen: Der Designer zeichnet seinen Screen, das Eigenschaften-Feld zeigt seine Attribute, der Code-Tab sein XML. Doppelklick:

- auf einen **color**- oder **font**-Knoten öffnet den Farb- oder Schrift-Editor;
- auf einen **convert**-Knoten öffnet den Convert-Assistenten;
- auf ein **Widget** oder einen **Screen** wechselt zum Code-Tab.

## Suchen

Tippen Sie in das Feld **Search...** über dem Baum, um nur passende Knoten zu sehen. Leeren Sie das Feld, um wieder den ganzen Baum zu sehen.

## Screens und Panels hinzufügen

- **Add Screen** (oder **Element → Screen**) erstellt `NewScreen` in Skin-Größe.
- Der neue Screen kommt in die Datei, in der Sie arbeiten: in die Wurzel von `skin.xml`, wenn die Zeile `skin` (oder einer ihrer Screens) gewählt ist, in einen Include, wenn der Include (oder einer seiner Screens) gewählt ist. Ein Screen wird nie in einem anderen Screen angelegt.
- Benennen Sie ihn im Eigenschaften-Feld um (`name`).

## Screens verschieben

**Drag & Drop:**

1. Drücken Sie die Maus auf einen Screen und ziehen Sie ihn.
2. Die Zeile, auf der er landen würde, wird hervorgehoben.
    - **Auf einen anderen Screen** gelegt: Er kommt direkt davor.
    - **Auf die Zeile `skin` oder einen Include** gelegt: Er kommt ans Ende dieser Datei.
    - Auf ein Widget gelegt: Das zählt als der Screen des Widgets.
3. Wo es nicht erlaubt ist, zeigt der Mauszeiger ein Verbotszeichen.

Ein Screen kann von `skin.xml` in einen Include wechseln oder zwischen Includes. Hat die Zieldatei schon einen Screen mit demselben Namen, verschiebt OSD ihn nicht und sagt es Ihnen.

**Move Up / Move Down** verschieben den gewählten Screen um eine Stelle, in der Wurzel oder in einem Include.

## Sortieren

- **Sort Screens** sortiert mit gewählter Zeile `skin` die Screens von `skin.xml`; mit gewähltem Include die Screens dieses Includes; mit gewähltem Screen seine Unterelemente mit Namen.
- **Sort → Case sensitive / Case insensitive** legt fest, ob Groß- und Kleinschreibung beim Vergleich zählt.
- **Sort → Restore original** stellt die Reihenfolge wieder her, die die Screens beim Öffnen hatten.

## Löschen

Wählen Sie ein Element und drücken Sie **Entf** (oder **Delete Element**). Mit **Settings → Experimental delete mode** zeigt der Baum Kontrollkästchen: Haken Sie mehrere Elemente an und drücken Sie **Entf**, um alle zu löschen.

## Rückgängig und Wiederholen

**Strg+Z** (Rückgängig) und **Strg+Y** (Wiederholen) gelten für Verschieben, Größe ändern, Eigenschaften, Hinzufügen, Löschen, Drag & Drop zwischen Dateien und die großen Premium-Aktionen (Apply to skin, Use roles in screens, Write the buttons), die jeweils als ein Schritt zählen.

Nach einer dieser großen Aktionen wird der Baum neu aufgebaut: Derselbe Screen wird wieder gewählt, aber die Änderungen *davor* lassen sich nicht mehr einzeln rückgängig machen.
