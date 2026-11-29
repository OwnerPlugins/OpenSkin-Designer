# 7. Der Code-Tab

Der Tab **Code** zeigt das XML des gewählten Elements in einem Editor mit Hervorhebung, Zeilennummern und Faltung.

## Bearbeiten und übernehmen

1. Wählen Sie ein Element im Baum; sein XML erscheint im Code-Tab.
2. Bearbeiten Sie das XML.
3. Drücken Sie **Sync**, um es zu übernehmen. Baum und Designer aktualisieren sich.

Wählen Sie einen anderen Knoten mit nicht übernommenen Änderungen, fragt OSD zuerst (Option **Show notification of unsaved changes in editor** in den Preferences).

**Edit Root** zeigt die ganze Datei mit jedem Screen gefaltet: praktisch, um einen Block zwischen Screens einzufügen oder die Struktur zu sehen.

## Suchen

Tippen Sie in das Feld **Search...** über dem Editor, um Text im Code zu finden.

## Faltung

Die Falt-Schaltflächen öffnen oder schließen alle Blöcke oder nur die Elemente innerhalb der Screens.

## Screens aus einem anderen Skin einfügen

Fügen Sie einen Screen ein, der größer als der Skin ist (zum Beispiel einen FHD-Screen in einen HD-Skin), warnt OSD mit Screen-Namen und Größe. Der Screen wird trotzdem übernommen, aber Teile liegen außerhalb des sichtbaren Bereichs. Um ganze Skins zu skalieren, nutzen Sie **Tools → Convert Skin** ([Kapitel 15](15-converter.md)).

Screens mit eigener `resolution="..."` (openATV) werden gegen diese geprüft.

## Zeilenumbruch

**Preferences → Word Wrap** bricht lange Zeilen im Editor um.
