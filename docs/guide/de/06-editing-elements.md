# 6. Elemente bearbeiten

## Ein Element hinzufügen

Wählen Sie einen Screen, dann:

| Befehl | Fügt hinzu |
| --- | --- |
| **Add Label** | `<eLabel>` – fester Text oder farbiges Rechteck |
| **Add Pixmap** | `<ePixmap>` – ein festes Bild |
| **Add Widget** | `<widget>` – Inhalt, den der Code füllt (`name=` oder `source=` + `render=`) |
| **Add Panel** | `<panel>` – eine wiederverwendbare Gruppe oder ein Verweis auf einen anderen Screen |
| **Element → Add OpenATV Element** | Fertige openATV-Elemente |
| Menü **Template** | Ihre eigenen XML-Stücke aus dem Ordner `templates` |

### Vorlagen

Legen Sie `.xml`-Dateien in den Ordner `templates` von OSD (der Ordner lässt sich in den Preferences ändern). Jede Datei erscheint im Menü **Template**; ein Klick fügt ihr XML in den gewählten Screen ein. Gute Beispiele: eine Uhr, ein Fortschrittsbalken, eine Liste in Ihrem üblichen Stil.

## Das Eigenschaften-Feld

Unter dem Baum listet das Eigenschaften-Feld die Attribute des gewählten Elements. Ändern Sie einen Wert und drücken Sie Enter: Der Designer aktualisiert sich sofort.

- **position** und **size**: Zahlen (`100,50`) oder Enigma2-Formen wie `center`, `e-20` (20 vom rechten/unteren Rand), `fill`.
- **Farben**: ein Farbname aus `<colors>` oder `#aarrggbb`.
- **Schriften**: `Name;Größe`, zum Beispiel `Regular;24`.

### Autovervollständigung

Attributnamen und Werte werden aus einer Liste angeboten:

- Mit einem in **Image Catalog** gewählten Image ist die Liste genau das, was dieses Image akzeptiert: Attributnamen, Renderer- und Converter-Namen, erlaubte Werte (zum Beispiel unterscheiden sich die Werte von `scrollbarMode` zwischen openATV und OpenPLi). Die eigenen Renderer und Converter des Skins ([Kapitel 10](10-check-skin.md)) werden ebenfalls angeboten.
- Ohne Image nutzt OSD seine eingebaute openATV-Liste, ergänzt durch eine lokale `skin.py`, falls vorhanden.
- **Preferences → Show attribute list** und **Use full attribute list** steuern diese Liste.

## Nützliche Attribute

| Attribut | Beispiel | Wirkung |
| --- | --- | --- |
| `shadowColor`, `shadowOffset` | `shadowColor="#00000000" shadowOffset="2,2"` | Textschatten |
| `wrap` | `wrap="ellipsis"` | Langen Text mit … kürzen |
| `fontScale` | `fontScale="size;30"` | Schriftgröße überschreiben |
| `lineHeight` | `lineHeight="1.8"` | Zeilenabstand |
| `entryFontScale` | `entryFontScale="size;30"` | Schriftgröße der Listeneinträge |
| `separatorLineColor`, `separatorLineSize` | | Linien zwischen Listeneinträgen |
| `sliderPixmap` | | Bild für den Schieberegler |

Nicht jedes Image unterstützt jedes Attribut: [Check Skin Against Image](10-check-skin.md) zeigt, welche das gewählte Image nicht kennt.

## Der Convert-Assistent

Doppelklicken Sie auf einen `<convert>`-Knoten, um den Converter-Typ und sein Argument zu ändern, mit der Liste der Werte, die der Converter akzeptiert.
