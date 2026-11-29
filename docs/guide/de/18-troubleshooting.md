# 18. Fehlerbehebung

| Was Sie sehen | Was tun |
| --- | --- |
| „No catalogs on this PC yet" | **Tools → Image Catalog... → Download / Update** |
| „This catalog cannot be read" | Die Datei ist beschädigt: erneut **Download / Update** |
| „Choose the image first in Tools > Image Catalog" | Wählen Sie das Image in Image Catalog |
| Download fehlgeschlagen | Internetverbindung und Katalogadresse prüfen; später erneut versuchen |
| Viele Fehler für Renderer oder Converter des Skins (z. B. Aglare*) | **Skin components...** im Prüffenster ([Kapitel 10](10-check-skin.md)) |
| Fehler für `BP_PKT`, `EGPosterVod`... | Sie gehören zu Plugins: in Ordnung, wenn das Plugin auf dem Receiver installiert ist |
| „This element is no longer in the skin" | Sie haben es nach der Prüfung geändert: Prüfung wiederholen |
| Ein Screen wird ohne Hintergrund gezeichnet | Das Hintergrundbild fehlt: OSD zeichnet stattdessen einen dunklen Hintergrund; den Bildpfad prüfen |
| Ein Bild wird nicht angezeigt | Pfad prüfen: absolute Receiver-Pfade (`/usr/share/...`) werden im Ordner `skins` und im Skin-Ordner gesucht |
| Eine Schrift sieht falsch aus | Die Schriftdatei in den Ordner `fonts` kopieren oder eine **Fallback font** setzen |
| Auflösungswarnung beim Einfügen | Der Screen ist größer als der Skin; Größe anpassen oder **Convert Skin** nutzen |
| Der neue Screen ist in einem Include gelandet | Der Include (oder einer seiner Screens) war gewählt: die Zeile `skin` wählen oder den Screen in die Wurzel ziehen |
| Drag & Drop startet nicht | Nur Screens in der Wurzel oder in einem Include lassen sich ziehen, keine Widgets |
| Farbtasten doppelt | Der Screen nutzt ein `<panel>` für seine Tasten: eine der beiden entfernen oder Rückgängig drücken |
| Ein Premium-Menü meldet „requires a premium license" | **Tools → License** |
| Das Programm verhält sich nach einem Update seltsam | Einstellungen und Lizenz wurden vor dem Update in einem Sicherungsordner in `%TEMP%` gespeichert |

## Protokoll

OSD schreibt in ein Protokoll, was es tut (Zeilen beginnen mit `[SKIN]`, `[COLORS]`, `[BUTTONS]`, `[COVERAGE]`...). Hängen Sie bei einer Problemmeldung das Protokoll und den Skin an.

## Hilfe

- Die Issues im GitHub-Repository von OpenSkin Designer.
- Das Forum Linuxsat-support.com.
