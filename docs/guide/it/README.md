# OpenSkin Designer – Guida utente

OpenSkin Designer (OSD) è un editor per Windows delle skin Enigma2. Vedi ogni screen della skin come apparirà sul decoder, la modifichi con il mouse o in XML, e la controlli rispetto all'immagine (openATV, OpenPLi, OpenViX, ...) per cui è fatta.

OpenSkin Designer MOD è sviluppato da **odem2014 (popking159)** e **Lululla**, che ha fatto la maggior parte dello sviluppo dalla versione 4.2.1. È basato su OpenSkin Designer, evoluzione di e2skinner di schischu65. Questa guida riguarda la versione **5.2.0.0**. Non serve essere skinner: ogni capitolo spiega prima a cosa serve una funzione, poi i passi.

> I nomi di menu e pulsanti sono scritti come nella versione inglese del programma. Se usi OSD in italiano li trovi tradotti, nello stesso posto.

## Indice

1. [Primi passi](01-getting-started.md) – installazione, primo avvio, lingua, gratis e premium
2. [La finestra principale](02-main-window.md) – albero, designer, scheda Code, proprietà
3. [Aprire, creare e salvare le skin](03-skins-and-files.md) – cartelle, include, altri XML, backup
4. [L'albero della skin](04-skin-tree.md) – screen, panel, include, ricerca, ordinamento, trascinamento, annulla
5. [Il designer](05-designer.md) – zoom, righelli, griglia, marker, widget condizionali, unità
6. [Modificare gli elementi](06-editing-elements.md) – label, pixmap, widget, panel, template, proprietà
7. [La scheda Code](07-code-tab.md) – editor XML, ricerca, applicare le modifiche, avviso di risoluzione
8. [Colori, font e window style](08-colors-fonts-windowstyles.md) – gli editor classici, la trasparenza
9. [Image Catalog](09-image-catalog.md) – scegliere l'immagine, scaricare i cataloghi, suggerire un'immagine
10. [Controllare una skin](10-check-skin.md) – errori, avvisi, suggerimenti, componenti della skin
11. [Screen Coverage](11-screen-coverage.md) *(premium)* – cosa manca, scheletri, Add to skin
12. [Color Profiles](12-color-profiles.md) *(premium)* – palette, ruoli, profili, migrare una skin
13. [Color Buttons](13-color-buttons.md) *(premium)* – un solo stile di tasti per tutte le screen
14. [Lavorare con il decoder](14-receiver.md) – FTP, Telnet, import ed export
15. [Convertire una skin](15-converter.md) – HD, FHD, WQHD, UHD
16. [Preferenze](16-preferences.md) – tutte le impostazioni
17. [Scorciatoie da tastiera](17-shortcuts.md)
18. [Problemi comuni](18-troubleshooting.md)
19. [Per chi mantiene il progetto](19-maintainers.md) – cataloghi, traduzioni, guida, build
20. [Changelog](20-changelog.md)

## Gratis e premium in breve

| Funzione | Gratis | Premium |
| --- | --- | --- |
| Designer, albero, scheda Code, colori, font, window style | Sì | Sì |
| Image Catalog, autocompletamento per l'immagine scelta | Sì | Sì |
| Check Skin Against Image, componenti della skin | Sì | Sì |
| Trascinamento delle screen, annulla | Sì | Sì |
| Screen Coverage, scheletri, Add to skin | – | Sì |
| Color Profiles, migrazione dei colori ai ruoli | – | Sì |
| Color Buttons | – | Sì |
| Telnet, import ed export verso il decoder, Skin Information, Skin Converter | – | Sì |

## Due parole sui termini

- **Skin**: la cartella con `skin.xml`, i suoi file include, le immagini e i font.
- **Screen**: un `<screen>` della skin, per esempio `InfoBar` o `ChannelSelection`.
- **Immagine**: la distribuzione Enigma2 installata sul decoder (openATV, OpenPLi, ...). Ogni immagine ha screen, widget e attributi un po' diversi.
- **Include**: un file XML caricato da `skin.xml` con `<include filename="..."/>`.

## Crediti

- **Lululla** – manutentore di OpenSkin Designer MOD; la maggior parte dello sviluppo dalla 4.2.1 alla 5.2 (.NET 10, convertitore, include, template, Telnet, licenza, cataloghi delle immagini e gli strumenti di questa guida).
- **odem2014 / popking159** – OpenSkin Designer MOD, gradienti e maschere dei corner radius (4.2.0).
- **Humaxx** – versioni dalla 3.2.3 alla 3.3 (lingue, modalità di eliminazione, notifiche, molte correzioni).
- **Scrounger** – versioni dalla 3.2.0 alla 3.2.2 (converter, font, list box, immagini).
- **Jason Hood** – MOD 3.1 (supporto include e panel, font alias).
- **kitte888** – 3.2.6.6 (gradienti, corner radius).
- **schischu65** – e2skinner, il programma originale (2009).
- I team Enigma2 (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA) – i sorgenti pubblici da cui nascono i cataloghi.
- Gli utenti di Linuxsat-support.com – test e suggerimenti.

La storia completa di ogni versione è nel [README del repository](../../../README.md#changelog).
