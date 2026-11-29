# 13. Color Buttons *(premium)*

I tasti rosso, verde, giallo e blu compaiono nella maggior parte delle screen. **Tools → Color Buttons...** ne definisce l'aspetto una volta sola e lo scrive nelle screen.

## Perché OSD deve stare attento

Il codice di ogni screen crea i tasti in modi diversi:

| Creato nel codice come | Va scritto nella skin come |
| --- | --- |
| StaticText | `<widget source="key_red" render="Label" .../>` |
| Label o Button | `<widget name="key_red" .../>` |

La forma sbagliata blocca la screen. OSD legge dal catalogo dell'immagine la forma giusta per ogni screen, e scrive solo i tasti che il codice di quella screen crea.

## Passi

1. Scegli l'immagine in Image Catalog.
2. Seleziona una screen nell'albero (oppure no, per lavorare su tutte).
3. **Tools → Color Buttons...**.
4. Scegli lo **stile**:
    - **Filled**: il testo sopra il colore;
    - **Color bar under the text**: una barra colorata sotto il testo;
    - **Icon + text**: il file dell'icona usa `{color}`, per esempio `buttons/{color}.png` diventa `buttons/red.png`;
    - **Colored text only**: solo il testo colorato.
5. Regola **larghezza**, **altezza**, **spazio tra i tasti**, **margine sinistro** e **inferiore**, **altezza della barra**, **dimensione dell'icona** e **font** (`Regular;24`). L'anteprima usa i colori della skin.
6. Scegli **dove**: la screen selezionata, o tutte le screen il cui codice ha i tasti colorati.
7. Lascia spuntato **Remove the key_red ... key_blue widgets already in those screens**, altrimenti i tasti diventano doppi.
8. Premi **Write the buttons**.

**Save style** salva lo stile in `osd_buttons.json`.

## Da sapere

- Gli elementi generati stanno tra due commenti, `<!-- osd:buttons begin -->` e `<!-- osd:buttons end -->`. Riscrivendo vengono sostituiti solo loro.
- I colori sono nomi di ruoli (`key_red`, `key_text`, `key_back`): un profilo colore ricolora anche i tasti.
- Le screen che usano un `<panel>` per i loro tasti (Aglare lo fa) avrebbero i tasti doppi: OSD ti dice quante screen usano panel, controllale.
- Annulla riporta indietro tutta l'operazione in un passo.
