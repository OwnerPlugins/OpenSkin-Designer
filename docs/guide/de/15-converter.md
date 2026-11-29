# 15. Einen Skin konvertieren *(Premium)*

**Tools → Convert Skin...** erstellt eine Kopie des Skins in einer anderen Auflösung: HD 1280x720, FHD 1920x1080, WQHD 2560x1440 oder UHD 3840x2160.

## Schritte

1. Öffnen Sie den Skin.
2. **Tools → Convert Skin...**.
3. Wählen Sie die **Zielauflösung** und geben Sie dem konvertierten Skin einen Namen.
4. Haken Sie **Rescale images** an, um auch PNG-, JPG-, BMP- und GIF-Bilder zu skalieren.
5. Wählen Sie die **zu konvertierenden Dateien**: Alle XML-Dateien des Skin-Ordners werden aufgelistet; `skin.xml` wird immer konvertiert. Ist keine Datei angehakt, werden alle konvertiert.
6. Starten. Die Statusleiste zeigt Schritt, Datei und Fortschritt; **Cancel** bricht jederzeit ab.

Die Konvertierung: kopiert die Skin-Dateien → konvertiert `skin.xml` → konvertiert die gewählten Includes → skaliert die Bilder. Der konvertierte Skin öffnet sich am Ende.

## Regeln und Kategorien

Was skaliert wird, bestimmen **Regeln**, gruppiert in **Kategorien** (Schriften, Rahmen, Eckenradius, ...).

- Haken Sie eine **Kategorie** an oder ab, um alle ihre Regeln ein- oder auszuschalten.
- **Add Category** / **Edit Category** / **Remove Category**: Ihre eigenen Kategorien (die Standardkategorien sind geschützt).
- **Add Rule**: Name, XML-Attribut und **Skalierungsmodus**. **Edit Rule** / **Remove Rule** gelten für Ihre eigenen Regeln.
- **Select All** / **Deselect All** schalten alle Regeln ein oder aus.

Beispiel: Eine Regel für das Attribut `itemHeight` mit vertikalem Skalierungsmodus macht Listenzeilen beim Wechsel von HD auf FHD höher.
