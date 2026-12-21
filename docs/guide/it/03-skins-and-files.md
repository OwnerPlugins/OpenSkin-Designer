# 3. Aprire, creare e salvare le skin

## Aprire una skin

| Comando | Quando usarlo |
| --- | --- |
| **File → Open** | Una skin nella cartella `skins` di OSD |
| **File → Open skin from folder...** | Una skin ovunque: un altro disco, una cartella di rete, un repository clonato |
| **File → Open other XML from same folder...** | Un altro XML della stessa skin, per esempio `skin_alt.xml` |
| **File → Open Screen** | Una singola screen salvata come file XML a sé |
| **File → Import Screen** | Copia nella skin aperta le screen di un file XML (vengono importate tutte) |

Quando apri una skin, OSD legge `skin.xml` e tutti i file che include, e li mostra nell'albero. La barra del titolo mostra il nome della skin e la risoluzione, per esempio *Aglare-FHD – 1920x1080*.

## Creare una skin nuova

1. **File → New** (o il pulsante *Create new skin*).
2. Scegli la risoluzione: 1280x720 (HD), 1366x768, 1920x1080 (FHD), 2560x1440 (WQHD), 3840x2160 (UHD) o 1920x2160.
3. Dai un nome alla skin. OSD crea la cartella `skins\<nome>` con un `skin.xml` di base e la apre. Se la cartella esiste già, chiede prima di sovrascrivere.

## I file include

Le skin grandi dividono le screen in più file:

```xml
<skin>
  <include filename="skin_templates.xml"/>
  <screen name="InfoBar" ...> ... </screen>
</skin>
```

- Un include appare nell'albero come **include : nome del file**, con le sue screen sotto.
- Seleziona un include per vederne il contenuto nella scheda Code; **Sync** scrive la modifica nel file include.
- **Element → Create New Include File** crea un include vuoto e lo aggiunge alla skin.
- **Tasto destro su una screen → Create Include** sposta le screen selezionate in un nuovo file include.
- **Tasto destro → Expand all** apre tutti gli include.
- Le screen di un include si modificano come le altre (tab Code, designer, proprietà, Annulla); le modifiche vengono salvate nel file incluso.
- Un include con `conditional="..."` è segnato **[?]** in oro: Enigma2 lo carica solo se esiste la screen o il plugin indicato; OSD lo carica sempre.
- Se il percorso di un include nomina un'altra cartella di skin (la skin è stata rinominata), OSD cerca il file nella skin aperta e scrive un avviso nel log.
- Colori, font, window style e risoluzione vengono letti da tutti gli include, nello stesso ordine di Enigma2: vale l'ultima definizione.

Le modifiche agli include restano in memoria finché non salvi, come quelle a `skin.xml`.

## Salvare

- **File → Save** (o il pulsante Save) scrive `skin.xml` **e tutti i file include** aperti nell'albero.
- **File → Save As** salva la skin con un altro nome.
- Se chiudi o apri un'altra skin con modifiche non salvate, OSD chiede: **Sì** = salva e continua, **No** = continua senza salvare, **Annulla** = resta qui.
- L'**Auto-save** (Preferences) può salvare ogni pochi minuti.

OSD tiene anche copie di backup dei file che riscrive nella cartella della skin; i backup vecchi si possono ripulire.

## File che OSD aggiunge alla cartella della skin

| File | Scritto da | Lo usa Enigma2? |
| --- | --- | --- |
| `osd_colors.json` | Color Profiles | No, viene ignorato |
| `osd_buttons.json` | Color Buttons | No, viene ignorato |

Puoi cancellarli: perdi solo i profili o lo stile dei tasti salvati.
