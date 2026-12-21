# 3. Skins öffnen, erstellen und speichern

## Einen Skin öffnen

| Befehl | Wofür |
| --- | --- |
| **File → Open** | Ein Skin im Ordner `skins` von OSD |
| **File → Open skin from folder...** | Ein Skin irgendwo: andere Festplatte, Netzwerkfreigabe, geklontes Repository |
| **File → Open other XML from same folder...** | Eine andere XML-Datei desselben Skins, zum Beispiel `skin_alt.xml` |
| **File → Open Screen** | Ein einzelner Screen, als eigene XML-Datei gespeichert |
| **File → Import Screen** | Kopiert die Screens einer XML-Datei in den offenen Skin (alle werden importiert) |

Beim Öffnen liest OSD `skin.xml` und alle eingebundenen Dateien und zeigt sie im Baum. Die Titelleiste zeigt Skin-Namen und Auflösung, zum Beispiel *Aglare-FHD – 1920x1080*.

## Einen neuen Skin erstellen

1. **File → New** (oder die Schaltfläche *Create new skin*).
2. Wählen Sie die Auflösung: 1280x720 (HD), 1366x768, 1920x1080 (FHD), 2560x1440 (WQHD), 3840x2160 (UHD) oder 1920x2160.
3. Geben Sie dem Skin einen Namen. OSD erstellt den Ordner `skins\<Name>` mit einer einfachen `skin.xml` und öffnet ihn. Existiert der Ordner schon, fragt es vor dem Überschreiben.

## Include-Dateien

Große Skins verteilen ihre Screens auf mehrere Dateien:

```xml
<skin>
  <include filename="skin_templates.xml"/>
  <screen name="InfoBar" ...> ... </screen>
</skin>
```

- Ein Include erscheint im Baum als **include : Dateiname**, mit seinen Screens darunter.
- Wählen Sie einen Include, um seinen Inhalt im Code-Tab zu sehen; **Sync** schreibt die Änderung in die Include-Datei.
- **Element → Create New Include File** erstellt einen leeren Include und fügt ihn dem Skin hinzu.
- **Rechtsklick auf einen Screen → Create Include** verschiebt die gewählten Screens in eine neue Include-Datei.
- **Rechtsklick → Expand all** öffnet alle Includes.
- Screens in einem Include werden wie alle anderen bearbeitet (Code-Tab, Designer, Eigenschaften, Rückgängig); die Änderungen werden in der eingebundenen Datei gespeichert.
- Ein Include mit `conditional="..."` ist gold mit **[?]** markiert: Enigma2 lädt ihn nur, wenn der dort genannte Screen oder das Plugin existiert; OSD lädt ihn immer.
- Nennt der Pfad eines Includes einen anderen Skin-Ordner (der Skin wurde umbenannt), sucht OSD die Datei im geöffneten Skin und schreibt einen Hinweis ins Protokoll.
- Farben, Schriften, Window Styles und Auflösung werden aus allen Includes gelesen, in derselben Reihenfolge wie Enigma2: die letzte Definition gilt.

Änderungen an Includes bleiben bis zum Speichern im Speicher, wie die an `skin.xml`.

## Speichern

- **File → Save** (oder die Schaltfläche Save) schreibt `skin.xml` **und alle Include-Dateien**, die im Baum offen sind.
- **File → Save As** speichert den Skin unter neuem Namen.
- Schließen oder öffnen Sie einen anderen Skin mit ungespeicherten Änderungen, fragt OSD: **Ja** = speichern und weiter, **Nein** = ohne Speichern weiter, **Abbrechen** = bleiben.
- **Auto-save** (Preferences) kann alle paar Minuten speichern.

OSD legt außerdem Sicherungskopien der Dateien an, die es im Skin-Ordner neu schreibt; alte Sicherungen lassen sich aufräumen.

## Dateien, die OSD im Skin-Ordner anlegt

| Datei | Geschrieben von | Nutzt Enigma2 sie? |
| --- | --- | --- |
| `osd_colors.json` | Color Profiles | Nein, wird ignoriert |
| `osd_buttons.json` | Color Buttons | Nein, wird ignoriert |

Sie können sie löschen; Sie verlieren nur die gespeicherten Profile oder den Tastenstil.
