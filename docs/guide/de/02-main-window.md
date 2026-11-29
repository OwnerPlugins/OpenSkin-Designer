# 2. Das Hauptfenster

Das Fenster hat vier Teile.

| Teil | Wo | Wozu |
| --- | --- | --- |
| **Skin-Baum** | links | Jedes Element des Skins: Screens, Panels, Includes, Farben, Schriften, Widgets |
| **Designer** | Mitte, Tab *Designer* | Der gewählte Screen, gezeichnet wie auf dem Receiver; mit der Maus verschieben und Größe ändern |
| **Code** | Mitte, Tab *Code* | Das XML des gewählten Elements, mit Hervorhebung und Faltung |
| **Eigenschaften** | links, unter dem Baum | Die Attribute des gewählten Elements (Position, Größe, Farben, Schrift...) |

## Symbolleisten

Die Hauptsymbolleiste, von links nach rechts:

| Schaltfläche | Aktion |
| --- | --- |
| Exit | Beendet OSD |
| New / Open / Save | Skin erstellen, öffnen und speichern |
| Add Label / Add Pixmap / Add Widget | Fügt dem gewählten Screen ein Element hinzu |
| Delete Element | Löscht das gewählte Element |
| Undo / Redo | Letzte Änderung rückgängig machen oder wiederholen |
| Hide Root | Blendet den Baum aus oder ein, für mehr Platz im Designer |
| Edit Root | Zeigt die ganze Datei im Code-Tab, mit gefalteten Screens |
| Add Include | Fügt dem Skin ein `<include>` hinzu |
| Add Screen / Add Panel | Neuer Screen oder neues Panel |
| Move Up / Move Down | Verschiebt den gewählten Screen um eine Stelle |
| Sort Screens | Sortiert die Screens alphabetisch (siehe Menü **Sort**) |
| Telnet | Öffnet das Telnet-Fenster *(Premium)* |

Die Designer-Leiste (über dem Designer) wird in [Kapitel 5](05-designer.md) erklärt.

## Menüs

| Menü | Inhalt |
| --- | --- |
| **File** | New, Open, Open skin from folder, Open other XML from same folder, Open Screen, Import Screen, Save, Save As |
| **Edit** | Undo, Redo, löschen |
| **Element** | Screen, Panel, Label, Pixmap, Widget, Include hinzufügen; Add OpenATV Element; Create New Include File |
| **Template** | Fertiges XML aus dem Ordner `templates` einfügen |
| **Settings** | Preferences, Colors, Fonts, Resolution, WindowStyles, Optionen |
| **Sort** | Case sensitive, Case insensitive, Restore original |
| **Tools** | Convert Skin, Telnet Commands, Import/Export Skin, Skin Information, Image Catalog, Check Skin Against Image, Screen Coverage, Color Profiles, Color Buttons, License |
| **Units** | Pixels, Millimeters, Centimeters, Inches (für Lineale und Eigenschaften) |
| **?** | Information (Info), Check for updates, Keyboard Shortcuts, User guide |

## Statusleiste

Die Leiste unten zeigt das Raster (*Grid: Off* oder die Schrittweite in Pixeln) und kurze Meldungen zur letzten Aktion.
