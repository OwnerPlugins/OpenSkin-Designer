# 11. Screen Coverage *(Premium)*

**Tools → Screen Coverage...** beantwortet die Frage: *Welche Screens des Images zeichnet mein Skin, und welche würden mit dem Standardaussehen oder ganz ohne Skin erscheinen?* Dafür muss ein Image in Image Catalog gewählt sein.

## Die Zusammenfassung

Die obere Zeile nennt den Anteil der Image-Screens, die der Skin definiert, und wie viele fertig sind, das Standardaussehen des Images nutzen oder gar keinen Skin haben.

## Filter

| Filter | Zeigt |
| --- | --- |
| To do | Screens, die nicht im Skin sind (Standardaussehen + ohne Skin) |
| No skin at all | Screens, die ohne Grafik erscheinen würden |
| Default look of the image | Screens, die funktionieren, aber nicht Ihren Stil haben |
| Done | Screens, die der Skin definiert |
| Not used | Screens im Skin, die dieses Image nie sucht (Hilfs-Screens, andere Images, Plugins) |
| All | Alles |

**Include plugin screens** und **Include front panel (LCD) screens** zählen diese Screens mit.

## Zustände

- **Done**: Der Skin hat einen Screen mit einem der Namen, die der Code sucht.
- **Default look**: Das Image hat einen eigenen Standard-Skin dafür.
- **No skin**: gar nichts.

Ein Screen hat oft mehrere Namen: enigma2 probiert sie der Reihe nach (zum Beispiel `ChannelSelection_PIG`, dann `ChannelSelection`). Die Liste zeigt sie alle, in dieser Reihenfolge.

## Gerüste und Add to skin

Wählen Sie einen Screen, um rechts ein **Gerüst** zu sehen: ein `<screen>` mit dem richtigen Namen, einer zum Skin passenden Größe und allen Widgets, die der Code erwartet, in einem einfachen Raster angeordnet, mit den Farbtasten unten.

- **Add to skin** setzt es ans Ende der Skin-Wurzel und wählt es im Baum; die Liste springt zum nächsten Screen. Sie können mehrmals hintereinander drücken. Verschieben Sie den Screen danach, wohin Sie wollen (Drag & Drop).
- **Copy skeleton** kopiert das XML, wenn Sie es lieber selbst einfügen.
- **Save as text...** speichert das ganze Ergebnis in einer `.txt`-Datei, Screen für Screen und nach Status gruppiert (fehlend, Fallback, abgedeckt).

Rückgängig entfernt einen hinzugefügten Screen.
