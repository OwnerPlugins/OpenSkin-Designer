# 1. Erste Schritte

## Installation

1. Laden Sie den Installer `OpenSkinDesigner_Setup.exe` aus den Releases des Repositorys herunter, oder das Zip mit den Programmdateien.
2. Starten Sie den Installer und behalten Sie den vorgeschlagenen Ordner, oder wählen Sie einen anderen.
3. Starten Sie **OpenSkin Designer** über das Startmenü.

OSD läuft unter **Windows 10 und 11** (64 Bit). Es braucht keine zusätzliche Laufzeitumgebung: Alles liegt im Programmordner.

Im Programmordner neben `OpenSkinDesigner.exe`:

| Ordner oder Datei | Inhalt |
| --- | --- |
| `skins` | Die Skins, die Sie mit **File → Open** öffnen |
| `fonts` | Schriften zum Zeichnen der Screens |
| `templates` | XML-Vorlagen des Menüs **Template** |
| `languages` | Übersetzungen (`*.lng`) |
| `catalogs` | Mit **Image Catalog** geladene Image-Kataloge |
| `skin_components` | Vom Receiver kopierte Renderer und Converter |
| `license.lic` | Ihre Premium-Lizenz, nach der Aktivierung |

Ihre Einstellungen werden in `%AppData%\OpenSkinDesigner\settings.json` gespeichert.

## Erster Start

1. OSD öffnet sich mit einem leeren Designer.
2. Wählen Sie die Sprache unter **Settings → Preferences → Language**. Die Menüs ändern sich sofort.
3. Öffnen Sie einen Skin mit **File → Open** (Skins im Ordner `skins`) oder **File → Open skin from folder...** (beliebiger Ordner, auch im Netzwerk).
4. Wählen Sie unter **Tools → Image Catalog...** das Image, für das der Skin gemacht ist (siehe [Kapitel 9](09-image-catalog.md)). Das ist freiwillig, aber Autovervollständigung, Skin-Prüfung und die Premium-Werkzeuge nutzen es.

## Kostenlos und Premium

Fast alles in OSD ist kostenlos. Einige Werkzeuge brauchen eine Premium-Lizenz: Screen Coverage, Color Profiles, Color Buttons, Telnet, Import und Export zum Receiver, Skin Information und Skin Converter. Die vollständige Liste steht im [Inhalt](README.md#kostenlos-und-premium-auf-einen-blick).

So aktivieren Sie eine Lizenz:

1. Öffnen Sie **Tools → License**.
2. Füllen Sie **Name**, **Email** und **Activation Key** aus und drücken Sie **Activate**.
3. Das Info-Fenster (**? → Information**) zeigt dann *License: Premium*.

Einen Schlüssel erhalten Sie beim Autor (die Adresse steht im Lizenz-Fenster).

## Updates

**? → Check for updates** vergleicht Ihre Version mit der neuesten auf GitHub. Gibt es eine neue Version, fragt OSD vor dem Update und kopiert zuerst `settings.json` und `license.lic` in einen Sicherungsordner im temporären Ordner.
