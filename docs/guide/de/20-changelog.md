# 20. Versionsgeschichte

## 5.2.2.7 – von Lululla

**Neu**

- Raster und horizontale Listen werden als Kacheln gezeichnet (`listOrientation` grid/orGrid, horizontal/orHorizontal): `itemWidth`, `itemHeight`, `itemSpacing`, `itemSpacingX/Y`; vorher als senkrechte Listen.
- Die gewählte Kachel wird mit `selectionZoom` vergrößert (openATV "20" = +20 %, OpenViX/OpenBH "115" = 115 %).
- OpenViX/OpenBH-Karussell: `carousel`, `carouselFocus`, `carouselZoom`, `carouselCenterWidth/Height`, leere Plätze ohne `enableWrapAround`, waagerecht und senkrecht.
- OpenViX/OpenBH-Listenüberschriften: eine Beispiel-Überschrift mit `headerHeight`, `headerBackgroundColor`, `headerForegroundColor`, `headerFont`, `headerHalign/Valign`, `headerTextOffset` und der Linie (bottom, top, split, none).
- OpenPLi/teamBlue: Farben foreground/background NotCrypted, Crypted, Encrypted.
- HDSatelit: `selectionBackgroundColor`/`selectionForegroundColor` und ein Rahmen um die gewählte Zeile (`itemBorderWidthSelected`/`ColorSelected`).
- Alle 7 Images (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, OpenSPA, HDSatelit): 0 fehlende Attribute und 0 unbekannte Werte in den Katalogen.

**Behoben**

- Bedingte Widgets, Modus Default: `Invert` von `ConditionalShowHide` wurde ignoriert („Encrypted“ und „Free to air“ überlagerten sich).
- Der Platzhaltertext eines Widgets ohne Beispieltext (z. B. `session.Event_Now`) steht in einer Zeile, statt in kleinen Widgets umzubrechen.
- Listen: die gewählte Zeile nimmt Hintergrund- und Textfarbe aus dem Skin (vorher nur aus den Eigenschaften: gelber Text).
- Der Updater liest `version.txt` und das Zip direkt aus OwnerPlugins/OpenSkin-Designer.

## 5.2.2.6 – von Lululla

**Behoben**

- Screens in eingebundenen Dateien lassen sich wieder bearbeiten: Änderungen im Code-Tab, Verschieben von Widgets, Eigenschaften und Rückgängig werden übernommen und in der eingebundenen Datei gespeichert (vorher wurde nichts gespeichert und der Designer zeigte nur den Hintergrund).
- Übernehmen im Code-Tab auf einem Include-Knoten ändert die eingebundene Datei und lässt die `<include>`-Zeile in skin.xml stehen.
- Listen mit TemplatedMultiContent ohne Attribut `itemHeight` nutzen die Zeilenhöhe aus dem Template ("itemHeight": 75 oder "default": (75, [...])), wie Enigma2.

## 5.2.2.5 – von Lululla

**Neu**

- Die Auflösung wird auch aus Includes gelesen (`<output id="0">`, wie in MetrixHD `skin_base.xml`); Ausgaben für das Frontdisplay werden ignoriert. **Convert Skin** ändert die Auflösung in jeder Datei, die sie festlegt.
- Schriften werden aus allen Includes gelesen; Änderungen werden in der Datei gespeichert, die die Schrift festlegt. Liberation Sans liegt OSD als Ersatz für die Vorschau bei, die Statusleiste nennt fehlende Schriftdateien.
- Benannte Verläufe als Screen-Hintergrund werden als Verlauf gezeichnet.
- Bedingte Includes (`conditional`) sind im Baum mit **[?]** markiert, mit Tooltip.
- Includes werden auch gefunden, wenn der Skin-Ordner anders heißt (Hinweis im Protokoll).
- Protokoll in `%TEMP%\OpenSkinDesigner\log.txt`: **? → Log** stellt die Stufe ein (Aus / Normal / Ausführlich) und öffnet das Protokoll oder seinen Ordner. Hängt der Designer, steht im Protokoll, welches Element gerade gezeichnet wurde.
- openATV-Bordersets mit Farben: `<color pos="bpTop" color="..." thickness="..."/>` in `bsWindow` und `bsListboxEntry`.
- openATV: runder Slider und Progress (`orCircular`, `orClockwise`, `orCounterClockwise`, `ringWidth`) und alle Ausrichtungen der Balken (`orHorizontal`, `orLeftToRight`, `orRightToLeft`, `orVertical`, `orTopToBottom`, `orBottomToTop`).
- Aktuelle und alte Attributnamen werden beide gelesen (`horizontalAlignment`/`halign`, `verticalAlignment`/`valign`, `alphaTest`/`alphatest`, `valueFont`/`secondFont`, `scrollbarForegroundColor`/`scrollbarSliderForegroundColor`...); beim Speichern bleibt der Name aus der Datei.
- Labels: `padding` (auch `textPadding`/`textOffset`), `textBorderColor` + `textBorderWidth`, `tabWidth`. Alle Widgets: `widgetBorderColor` + `widgetBorderWidth`.
- Listen: `backgroundColorEven` / `backgroundColorOdd` (`backgroundColorRows`), `spacing` + `spacingColor`, `backgroundGradientSelected`; `scrollbarMode` `showOnDemandShrink` und `showLeft...`.
- Bilder: alle `scale`-Werte von Enigma2 und `alphaBlend`.

**Behoben**

- Der Designer hängt nicht mehr mit Sanduhr bei Screens mit Listenrahmen der Größe 0 (z. B. BundesligaWQHD).
- Der Slider schreibt nicht mehr `orientation="vertical"`, das Enigma2 nicht annimmt.
- Bilder ohne `scale` werden nicht mehr gestreckt: Originalgröße, am Widget abgeschnitten, wie auf dem Receiver.
- Deutsche und italienische Übersetzung vervollständigt.

## 5.2.2.4 – von Lululla

**Behoben**

- Farben aus eingebundenen Dateien (auch verschachtelten Includes) werden geladen: PLi-FullNight `theme.xml`, MetrixHD `skin_base.xml` (keine magentafarbenen Hintergründe mehr).

## 5.2.2.2 – von Lululla

**Behoben**

- Verläufe auf nicht transparenten Labels wurden beim Zeichnen des Textes schwarz übermalt; jetzt sind sie sichtbar.
- Alpha-Vorschau: In Enigma2 ist Alpha invertiert (`00` = deckend, `FF` = transparent); mit aktivem *Alpha* waren deckende Farben unsichtbar und `transparent` schwarz.
- Die Verlaufs-Eigenschaften erzeugen mit benannten Verläufen keine Fehler mehr.
- Die Standardfarben der Labels (weißer Text, transparenter Hintergrund) folgen dem Enigma2-Alpha.

## 5.2.2.0 – von Lululla

**Neu**

- Benannte Verläufe: Eine Farbe in `<colors>`, deren Wert ein Verlauf ist (`<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>`), wird überall als Verlauf gezeichnet, wo ein Label, Slider, Fortschrittsbalken oder eine Listbox ihren Namen verwendet. 2 oder 3 Farben; ein Verlauf darf auf einen anderen benannten Verlauf zeigen.
- Verläufe mit der Option `alphaBlend` am Ende werden akzeptiert.

**Behoben**

- Ein benannter Verlauf, der dort verwendet wird, wo nur eine Vollfarbe gezeichnet werden kann, zeigt seine erste Farbe statt Magenta.

## 5.2.1.0 – von Lululla

**Neu**

- Reload Skin on the Box: Der Skin wird ohne Neustart von Enigma2 neu geladen, über das Begleit-Plugin OSD Skin Reload (beim ersten Mal per FTP installiert). Auf OpenViX und OpenBH startet das Plugin die Oberfläche neu.
- Export: nur neue oder geänderte Dateien senden (mit Liste und Sicherung der ersetzten) oder den ganzen Skin mit Sicherung.
- Der Export bietet an, ungespeicherte Änderungen zu speichern, und bricht ab, wenn der Code-Editor nicht übernommene Änderungen hat.
- Save as text in Check Skin Against Image und Screen Coverage.
- Skin-Prüfung: Farben und Schriften, die weder in `skin.xml` noch in einem Include definiert sind; `<colors>` / `<fonts>` innerhalb eines Screens.
- Die Image-Kataloge listen die Farben und Schriften der Standard-Skins des Images.

**Behoben**

- Der Export scheitert nicht mehr mit *Access denied*, wenn Samba das Umbenennen des Ordners verweigert; schreibgeschützte Dateien werden ebenfalls überschrieben.
- Der Export warnt, wenn der offene Skin bereits der auf der Receiver-Freigabe ist.

## 5.2.0.0 – von Lululla

**Neu**

- Image Catalog: Wählen Sie das Image, für das der Skin gemacht ist (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA). Die Kataloge werden aus den GitHub-Quellen der Teams erstellt und mit Download / Update geladen.
- Autovervollständigung und Wertelisten folgen dem gewählten Image.
- Check Skin Against Image: Fehler, Warnungen und Hinweise; Doppelklick führt zum Element.
- Skin-Komponenten: eigene Renderer und Converter des Skins aus lokalen Ordnern oder vom Receiver (FTP), mehrere Ordner zusammen.
- Screen Coverage *(Premium)*: welche Screens des Images der Skin definiert; Gerüste und Add to skin.
- Color Profiles *(Premium)*: Palette, Rollen und Profile; Apply to skin schreibt `<colors>` und den Window Style für das Image; Use roles in screens stellt bestehende Farben um.
- Color Buttons *(Premium)*: ein Tastenstil, in jeden Screen in der Form geschrieben, die sein Code braucht.
- Drag & Drop von Screens im Baum; Move Up / Down auch in Includes, mit Rückgängig.
- Suggest an image: öffnet eine fertige Anfrage auf GitHub.
- Benutzerhandbuch (dieses Dokument) online und als PDF über das Menü **?**.

**Behoben**

- Ein neuer Screen wird nie in einem anderen Screen angelegt; in einem Include wird er im Speicher hinzugefügt, mit Rückgängig.
- Rückgängig liest Includes nicht mehr von der Festplatte: ungespeicherte Änderungen an Includes bleiben erhalten.
- Rückgängig in einem Schritt für Apply to skin, Use roles in screens und Write the buttons; danach wird derselbe Screen wieder gewählt und neu gezeichnet.
- Warnung, wenn ein eingefügter Screen größer als die Skin-Auflösung ist; Abfrage Speichern / Weiter / Abbrechen bei ungespeicherten Änderungen.
- Übersetzungen für Texte mit Zeilenumbrüchen.

## 5.1.1.6 – von Lululla

- Ersatzhintergrund: einfarbig dunkler Hintergrund, wenn das Hintergrundbild fehlt.
- Rahmenpfade: auch in `./skins/skin_default/screens/` gesucht.
- Fehlende oder beschädigte Bilder stoppen das Zeichnen nicht mehr.
- Leere Rahmennamen werden übersprungen.

## 5.1.1.5 – von Lululla

- Der Baum wird nach XML-Änderungen im Code-Tab neu aufgebaut.
- Bearbeiten von Include-Dateien: Der Baum wird nach dem Speichern neu aufgebaut, die Auswahl bleibt.

Ältere Versionen, bis zu e2skinner von schischu65 (2009): siehe [README des Repositorys](../../../README.md#changelog).
