# 20. Changelog

## 5.2.2.7 – by Lululla

**Novità**

- Griglie e liste orizzontali disegnate a caselle (`listOrientation` grid/orGrid, horizontal/orHorizontal): `itemWidth`, `itemHeight`, `itemSpacing`, `itemSpacingX/Y`; prima venivano disegnate come liste verticali.
- La casella scelta si ingrandisce con `selectionZoom` (openATV "20" = +20 %, OpenViX/OpenBH "115" = 115 %).
- Carosello OpenViX/OpenBH: `carousel`, `carouselFocus`, `carouselZoom`, `carouselCenterWidth/Height`, caselle vuote senza `enableWrapAround`, orizzontale e verticale.
- Intestazioni delle liste OpenViX/OpenBH: una riga di intestazione di esempio con `headerHeight`, `headerBackgroundColor`, `headerForegroundColor`, `headerFont`, `headerHalign/Valign`, `headerTextOffset` e la linea (bottom, top, split, none).
- OpenPLi/teamBlue: colori foreground/background NotCrypted, Crypted, Encrypted.
- HDSatelit: `selectionBackgroundColor`/`selectionForegroundColor` e cornice attorno alla riga scelta (`itemBorderWidthSelected`/`ColorSelected`).
- Tutte e 7 le immagini (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, OpenSPA, HDSatelit): 0 attributi mancanti e 0 valori sconosciuti nei cataloghi.

**Correzioni**

- Widget condizionali, modalità Default: `Invert` di `ConditionalShowHide` veniva ignorato ("Encrypted" e "Free to air" si sovrapponevano).
- Il testo segnaposto di un widget senza testo di esempio (es. `session.Event_Now`) sta su una riga invece di andare a capo nei widget piccoli.
- Liste: la riga scelta prende i colori di sfondo e testo dalla skin (prima solo dalla griglia delle proprietà: testo giallo).
- L'aggiornamento legge `version.txt` e lo zip direttamente da OwnerPlugins/OpenSkin-Designer.

## 5.2.2.6 – by Lululla

**Correzioni**

- Le screen dentro i file inclusi si possono di nuovo modificare: le modifiche dal tab Code, lo spostamento dei widget, le proprietà e Annulla vengono applicati e salvati nel file incluso (prima non si salvava niente e il designer mostrava solo lo sfondo).
- Applicare il tab Code su un nodo include aggiorna il file incluso e lascia la riga `<include>` in skin.xml.
- Le liste con TemplatedMultiContent senza attributo `itemHeight` usano l'altezza riga del template ("itemHeight": 75 o "default": (75, [...])), come Enigma2.

## 5.2.2.5 – by Lululla

**Novità**

- La risoluzione viene letta anche dagli include (`<output id="0">`, come in MetrixHD `skin_base.xml`); le uscite del display frontale vengono ignorate. **Convert Skin** cambia la risoluzione in ogni file che la definisce.
- I font vengono letti da tutti gli include; le modifiche vengono salvate nel file che definisce il font. Liberation Sans è inclusa in OSD come sostituto per l'anteprima, e la barra di stato elenca i file dei font mancanti.
- I colori con gradiente usati come sfondo delle screen vengono disegnati sfumati.
- Gli include condizionali (`conditional`) sono segnati **[?]** nell'albero, con un tooltip.
- Gli include vengono trovati anche se la cartella della skin ha un altro nome (scritto nel log).
- Log in `%TEMP%\OpenSkinDesigner\log.txt`: **? → Log** imposta il livello (Spento / Normale / Dettagliato) e apre il log o la sua cartella. Se il designer si blocca, il log dice quale elemento stava disegnando.
- Borderset openATV a colori: `<color pos="bpTop" color="..." thickness="..."/>` in `bsWindow` e `bsListboxEntry`.
- openATV: Slider e Progress circolari (`orCircular`, `orClockwise`, `orCounterClockwise`, `ringWidth`) e tutti gli orientamenti delle barre (`orHorizontal`, `orLeftToRight`, `orRightToLeft`, `orVertical`, `orTopToBottom`, `orBottomToTop`).
- I nomi attuali e vecchi degli attributi vengono letti entrambi (`horizontalAlignment`/`halign`, `verticalAlignment`/`valign`, `alphaTest`/`alphatest`, `valueFont`/`secondFont`, `scrollbarForegroundColor`/`scrollbarSliderForegroundColor`...); salvando resta il nome del file.
- Label: `padding` (anche `textPadding`/`textOffset`), `textBorderColor` + `textBorderWidth`, `tabWidth`. Tutti i widget: `widgetBorderColor` + `widgetBorderWidth`.
- Liste: `backgroundColorEven` / `backgroundColorOdd` (`backgroundColorRows`), `spacing` + `spacingColor`, `backgroundGradientSelected`; `scrollbarMode` `showOnDemandShrink` e `showLeft...`.
- Immagini: tutti i valori `scale` di Enigma2 e `alphaBlend`.

**Correzioni**

- Il designer non si blocca più con la rotella sulle screen con bordi delle liste di misura 0 (es. BundesligaWQHD).
- Lo Slider non scrive più `orientation="vertical"`, che Enigma2 non accetta.
- Le immagini senza `scale` non vengono più stirate: grandezza naturale, tagliate al widget, come sul decoder.
- Traduzioni tedesca e italiana completate.

## 5.2.2.4 – by Lululla

**Correzioni**

- I colori dei file inclusi (anche include annidati) vengono caricati: PLi-FullNight `theme.xml`, MetrixHD `skin_base.xml` (niente più sfondi magenta).

## 5.2.2.2 – by Lululla

**Correzioni**

- I gradienti sulle label non trasparenti venivano coperti da un riempimento nero quando si disegnava il testo; ora si vedono.
- Anteprima dell'alfa: in Enigma2 l'alfa è invertito (`00` = opaco, `FF` = trasparente); con *Alfa* attivo i colori opachi erano invisibili e `transparent` era nero.
- Le proprietà dei gradienti non danno più errore con i gradienti con nome.
- I colori predefiniti delle label (testo bianco, sfondo trasparente) seguono l'alfa di Enigma2.

## 5.2.2.0 – by Lululla

**Novità**

- Gradienti con nome: un colore in `<colors>` il cui valore è un gradiente (`<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>`) viene disegnato sfumato ovunque label, slider, progress o listbox usano il suo nome. 2 o 3 colori; un gradiente può puntare a un altro gradiente con nome.
- Accettati i gradienti con l'opzione `alphaBlend` in fondo.

**Correzioni**

- Un gradiente con nome usato dove si può disegnare solo un colore pieno mostra il primo colore invece del magenta.

## 5.2.1.0 – by Lululla

**Novità**

- Ricarica la skin sul box: la skin si ricarica senza riavviare Enigma2, tramite il plugin compagno OSD Skin Reload (installato via FTP al primo uso). Su OpenViX e OpenBH il plugin riavvia la GUI.
- Export: invia solo i file nuovi o modificati (con elenco e backup di quelli sostituiti) oppure tutta la skin con backup.
- L'export chiede di salvare le modifiche non salvate e si ferma se l'editor del codice ha modifiche non applicate.
- Salva come testo in Check Skin Against Image e Screen Coverage.
- Controllo skin: colori e font non definiti in `skin.xml` né in alcun include; `<colors>` / `<fonts>` dentro una screen.
- I cataloghi delle immagini elencano colori e font delle skin predefinite dell'immagine.

**Correzioni**

- L'export non fallisce più con *Access denied* quando Samba non permette di rinominare la cartella; vengono sovrascritti anche i file in sola lettura.
- L'export avvisa quando la skin aperta è già quella sulla condivisione del decoder.

## 5.2.0.0 – by Lululla

**Novità**

- Image Catalog: scegli l'immagine per cui è fatta la skin (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA). I cataloghi sono costruiti dai sorgenti GitHub dei team e scaricati con Download / Update.
- L'autocompletamento e gli elenchi di valori seguono l'immagine scelta.
- Check Skin Against Image: errori, avvisi e suggerimenti; il doppio clic porta all'elemento.
- Componenti della skin: renderer e converter propri della skin da cartelle locali o dal decoder (FTP), più cartelle insieme.
- Screen Coverage *(premium)*: quali screen dell'immagine definisce la skin; scheletri e Add to skin.
- Color Profiles *(premium)*: palette, ruoli e profili; Apply to skin scrive `<colors>` e il window style per l'immagine; Use roles in screens migra i colori esistenti.
- Color Buttons *(premium)*: un solo stile di tasti scritto nelle screen nella forma che serve al codice di ogni screen.
- Trascinamento delle screen nell'albero; Move Up / Down anche dentro gli include, con Annulla.
- Suggest an image: apre una richiesta già pronta su GitHub.
- Guida utente (questo documento) online e in PDF dal menu **?**.

**Correzioni**

- Una nuova screen non viene mai creata dentro un'altra screen; dentro un include viene aggiunta in memoria, con Annulla.
- Annulla non rilegge più gli include dal disco: le modifiche non salvate agli include restano.
- Annulla in un solo passo per Apply to skin, Use roles in screens e Write the buttons; dopo Annulla la stessa screen viene riselezionata e ridisegnata.
- Avviso quando una screen incollata è più grande della risoluzione della skin; richiesta Salva / Continua / Annulla per le modifiche non salvate.
- Traduzioni per i testi con a capo.

## 5.1.1.6 – by Lululla

- Sfondo di riserva: sfondo scuro pieno quando manca l'immagine di sfondo.
- Percorsi dei bordi: cercati anche in `./skins/skin_default/screens/`.
- Immagini mancanti o rovinate non bloccano più il disegno.
- I nomi di bordo vuoti vengono saltati.

## 5.1.1.5 – by Lululla

- L'albero si ricostruisce dopo le modifiche XML nella scheda Code.
- Modifica dei file include: l'albero si ricostruisce dopo il salvataggio degli include, mantenendo la selezione.

Versioni precedenti, fino a e2skinner di schischu65 (2009): vedi il [README del repository](../../../README.md#changelog).
