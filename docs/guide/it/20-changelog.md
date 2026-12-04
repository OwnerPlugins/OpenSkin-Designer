# 20. Changelog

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
