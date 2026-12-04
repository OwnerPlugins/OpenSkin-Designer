# 11. Screen Coverage *(premium)*

**Tools → Screen Coverage...** risponde alla domanda: *quali screen dell'immagine disegna la mia skin, e quali comparirebbero con l'aspetto predefinito o senza skin?* Serve un'immagine scelta in Image Catalog.

## Il riepilogo

La riga in alto dà la percentuale di screen dell'immagine che la skin definisce, e quante sono fatte, usano l'aspetto predefinito dell'immagine o non hanno skin.

## Filtri

| Filtro | Mostra |
| --- | --- |
| To do | Le screen che non sono nella skin (aspetto predefinito + senza skin) |
| No skin at all | Le screen che comparirebbero senza grafica |
| Default look of the image | Le screen che funzionano ma non hanno il tuo stile |
| Done | Le screen che la skin definisce |
| Not used | Le screen della skin che questa immagine non cerca mai (screen di servizio, altre immagini, plugin) |
| All | Tutto |

**Include plugin screens** e **Include front panel (LCD) screens** aggiungono al conteggio quelle screen.

## Stati

- **Done**: la skin ha una screen con uno dei nomi che il codice cerca.
- **Default look**: l'immagine ha una sua skin predefinita per quella screen.
- **No skin**: niente del tutto.

Spesso una screen ha più nomi: enigma2 li prova in ordine (per esempio `ChannelSelection_PIG`, poi `ChannelSelection`). L'elenco li mostra tutti, in quell'ordine.

## Scheletri e Add to skin

Seleziona una screen per vedere a destra uno **scheletro**: una `<screen>` con il nome giusto, una dimensione adatta alla skin e tutti i widget che il codice si aspetta, disposti in una griglia semplice, con i tasti colorati in basso.

- **Add to skin** la mette in fondo alla radice della skin e la seleziona nell'albero; l'elenco passa alla screen successiva. Puoi premerlo più volte di fila. Poi sposta la screen dove vuoi (trascinamento).
- **Copy skeleton** copia l'XML, se preferisci incollarlo tu.
- **Salva come testo...** salva tutto il risultato in un file `.txt`, screen per screen e diviso per stato (mancanti, fallback, coperte).

Annulla toglie una screen aggiunta.
