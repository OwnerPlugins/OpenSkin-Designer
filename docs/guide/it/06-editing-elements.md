# 6. Modificare gli elementi

## Aggiungere un elemento

Seleziona una screen, poi:

| Comando | Aggiunge |
| --- | --- |
| **Add Label** | `<eLabel>` – testo fisso o un rettangolo colorato |
| **Add Pixmap** | `<ePixmap>` – un'immagine fissa |
| **Add Widget** | `<widget>` – contenuto riempito dal codice (`name=` oppure `source=` + `render=`) |
| **Add Panel** | `<panel>` – un gruppo riutilizzabile, o un rimando a un'altra screen |
| **Element → Add OpenATV Element** | Elementi openATV già pronti |
| Menu **Template** | I tuoi pezzi di XML dalla cartella `templates` |

### Template

Metti dei file `.xml` nella cartella `templates` di OSD (la cartella si cambia nelle Preferences). Ogni file compare nel menu **Template**; sceglierlo inserisce il suo XML nella screen selezionata. Esempi utili: un orologio, una barra di avanzamento, una lista con il tuo stile.

## Il pannello Proprietà

Sotto l'albero, il pannello Proprietà elenca gli attributi dell'elemento selezionato. Cambia un valore e premi Invio: il designer si aggiorna subito.

- **position** e **size**: numeri (`100,50`) o forme Enigma2 come `center`, `e-20` (20 dal bordo destro/inferiore), `fill`.
- **Colori**: un nome di colore di `<colors>` oppure `#aarrggbb`.
- **Font**: `Nome;dimensione`, per esempio `Regular;24`.

### Autocompletamento

I nomi e i valori degli attributi vengono proposti da un elenco:

- Con un'immagine scelta in **Image Catalog**, l'elenco è esattamente quello che accetta quell'immagine: nomi degli attributi, nomi di renderer e converter, valori accettati (per esempio i valori di `scrollbarMode` sono diversi tra openATV e OpenPLi). Vengono proposti anche i renderer e converter propri della skin ([capitolo 10](10-check-skin.md)).
- Senza immagine, OSD usa il suo elenco openATV interno, esteso da un `skin.py` locale se lo trova.
- **Preferences → Show attribute list** e **Use full attribute list** regolano questo elenco.

## Attributi utili

| Attributo | Esempio | Effetto |
| --- | --- | --- |
| `shadowColor`, `shadowOffset` | `shadowColor="#00000000" shadowOffset="2,2"` | Ombra del testo |
| `wrap` | `wrap="ellipsis"` | Taglia il testo lungo con … |
| `fontScale` | `fontScale="size;30"` | Cambia la dimensione del font |
| `lineHeight` | `lineHeight="1.8"` | Interlinea |
| `entryFontScale` | `entryFontScale="size;30"` | Dimensione del font nelle voci delle liste |
| `separatorLineColor`, `separatorLineSize` | | Linee tra le voci di una lista |
| `sliderPixmap` | | Immagine del cursore di uno slider |

Non tutte le immagini accettano tutti gli attributi: [Check Skin Against Image](10-check-skin.md) ti dice quali non conosce l'immagine scelta.

## Il Convert wizard

Doppio clic su un nodo `<convert>` per modificare il tipo di converter e il suo argomento, con l'elenco dei valori che il converter accetta.
