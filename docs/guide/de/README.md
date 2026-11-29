# OpenSkin Designer – Benutzerhandbuch

OpenSkin Designer (OSD) ist ein Windows-Editor für Enigma2-Skins. Sie sehen jeden Screen des Skins so, wie er auf dem Receiver aussehen wird, ändern ihn mit der Maus oder in XML und prüfen ihn gegen das Image (openATV, OpenPLi, OpenViX, ...), für das er gemacht ist.

OpenSkin Designer MOD wird von **odem2014 (popking159)** und **Lululla** entwickelt; Lululla hat seit Version 4.2.1 den größten Teil der Entwicklung übernommen. Er basiert auf OpenSkin Designer, einer Weiterentwicklung von e2skinner von schischu65. Dieses Handbuch gilt für Version **5.2.0.0**. Sie müssen kein Skinner sein: Jedes Kapitel erklärt zuerst, wofür eine Funktion da ist, dann die Schritte.

> Menü- und Schaltflächennamen sind so geschrieben wie in der englischen Version des Programms. Wenn Sie OSD auf Deutsch verwenden, finden Sie sie übersetzt an derselben Stelle.

## Inhalt

1. [Erste Schritte](01-getting-started.md) – Installation, erster Start, Sprache, kostenlos und Premium
2. [Das Hauptfenster](02-main-window.md) – Baum, Designer, Code-Tab, Eigenschaften
3. [Skins öffnen, erstellen und speichern](03-skins-and-files.md) – Ordner, Includes, andere XML-Dateien, Sicherungen
4. [Der Skin-Baum](04-skin-tree.md) – Screens, Panels, Includes, Suche, Sortieren, Drag & Drop, Rückgängig
5. [Der Designer](05-designer.md) – Zoom, Lineale, Raster, Marker, bedingte Widgets, Einheiten
6. [Elemente bearbeiten](06-editing-elements.md) – Labels, Pixmaps, Widgets, Panels, Vorlagen, Eigenschaften
7. [Der Code-Tab](07-code-tab.md) – XML-Editor, Suche, Änderungen übernehmen, Auflösungswarnung
8. [Farben, Schriften und Window Styles](08-colors-fonts-windowstyles.md) – die klassischen Editoren, Transparenz
9. [Image Catalog](09-image-catalog.md) – Image wählen, Kataloge laden, ein Image vorschlagen
10. [Einen Skin prüfen](10-check-skin.md) – Fehler, Warnungen, Hinweise, Skin-Komponenten
11. [Screen Coverage](11-screen-coverage.md) *(Premium)* – was fehlt, Gerüste, Add to skin
12. [Color Profiles](12-color-profiles.md) *(Premium)* – Palette, Rollen, Profile, einen Skin umstellen
13. [Color Buttons](13-color-buttons.md) *(Premium)* – ein Tastenstil für alle Screens
14. [Mit dem Receiver arbeiten](14-receiver.md) – FTP, Telnet, Import und Export
15. [Einen Skin konvertieren](15-converter.md) – HD, FHD, WQHD, UHD
16. [Einstellungen](16-preferences.md) – alle Einstellungen erklärt
17. [Tastenkürzel](17-shortcuts.md)
18. [Fehlerbehebung](18-troubleshooting.md)
19. [Für Betreuer](19-maintainers.md) – Kataloge, Übersetzungen, Handbuch, Build
20. [Versionsgeschichte](20-changelog.md)

## Kostenlos und Premium auf einen Blick

| Funktion | Kostenlos | Premium |
| --- | --- | --- |
| Designer, Baum, Code-Tab, Farben, Schriften, Window Styles | Ja | Ja |
| Image Catalog, Autovervollständigung für das gewählte Image | Ja | Ja |
| Check Skin Against Image, Skin-Komponenten | Ja | Ja |
| Drag & Drop von Screens, Rückgängig | Ja | Ja |
| Screen Coverage, Gerüste, Add to skin | – | Ja |
| Color Profiles, Farben auf Rollen umstellen | – | Ja |
| Color Buttons | – | Ja |
| Telnet, Import und Export zum Receiver, Skin Information, Skin Converter | – | Ja |

## Ein paar Begriffe

- **Skin**: der Ordner mit `skin.xml`, seinen Include-Dateien, Bildern und Schriften.
- **Screen**: ein `<screen>` des Skins, zum Beispiel `InfoBar` oder `ChannelSelection`.
- **Image**: die Enigma2-Distribution auf dem Receiver (openATV, OpenPLi, ...). Jedes Image hat etwas andere Screens, Widgets und Attribute.
- **Include**: eine XML-Datei, die `skin.xml` mit `<include filename="..."/>` lädt.

## Danksagung

- **Lululla** – Betreuer von OpenSkin Designer MOD; der größte Teil der Entwicklung von 4.2.1 bis 5.2 (.NET 10, Konverter, Includes, Vorlagen, Telnet, Lizenz, Image-Kataloge und die Werkzeuge dieses Handbuchs).
- **odem2014 / popking159** – OpenSkin Designer MOD, Farbverläufe und Eckenradius-Masken (4.2.0).
- **Humaxx** – Versionen 3.2.3 bis 3.3 (Sprachen, Löschmodus, Hinweise, viele Korrekturen).
- **Scrounger** – Versionen 3.2.0 bis 3.2.2 (Converter, Schriften, Listen, Bilder).
- **Jason Hood** – MOD 3.1 (Include- und Panel-Unterstützung, Alias-Schriften).
- **kitte888** – 3.2.6.6 (Farbverläufe, Eckenradius).
- **schischu65** – e2skinner, das ursprüngliche Programm (2009).
- Die Enigma2-Teams (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA) – die öffentlichen Quellen, aus denen die Kataloge entstehen.
- Die Nutzer von Linuxsat-support.com – Tests und Rückmeldungen.

Die vollständige Geschichte jeder Version steht im [README des Repositorys](../../../README.md#changelog).
