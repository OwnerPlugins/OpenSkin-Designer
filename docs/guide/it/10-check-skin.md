# 10. Controllare una skin

**Tools → Check Skin Against Image...** legge tutta la skin (file principale e include, con le modifiche non salvate) ed elenca cosa l'immagine scelta non accetterà. Non cambia niente.

## Leggere l'elenco

| Tipo | Significato | Cosa fare |
| --- | --- | --- |
| **Error** | Un renderer o converter che sull'immagine non esiste: la screen non si aprirà | Correggilo, a meno che lo installi un plugin |
| **Warning** | Un attributo che l'immagine non conosce: può essere ignorato o bloccare la screen | Guardalo: spesso è un errore di battitura o un attributo di un'altra immagine |
| **Hint** | Un nome vecchio di attributo, o colori scritti a mano | Pulizia facoltativa |

- **Doppio clic** su una riga (o **Go to element**) seleziona quell'elemento nell'albero e nel designer.
- La finestra resta aperta mentre correggi la skin; ripeti il controllo quando hai finito.
- **Copy list** copia tutto l'elenco come testo.
- Passa il mouse su una riga per leggere il messaggio intero.

I suggerimenti sono raggruppati: "*'alphatest' is an old name: use 'alphaTest'*" compare una volta per file, con il conteggio.

## Componenti della skin

Molte skin installano renderer e converter **propri**, per esempio Aglare (`AglarePosterX`, `AglareServName2`...). Non sono nel catalogo dell'immagine, quindi il controllo li darebbe per mancanti. Indica a OSD dove sono:

1. Nella finestra del controllo premi **Skin components...**.
2. Aggiungi una o più cartelle:
    - **Add folder...**: il pacchetto della skin (`enigma2-plugin-skins-aglare`), la sua cartella `usr\lib\enigma2\python\Components`, o direttamente `Converter` / `Renderer`. OSD trova la cartella giusta.
    - **Download from the box**: copia `Components/Converter` e `Components/Renderer` dal decoder con le impostazioni FTP di OSD. La copia va nella cartella `skin_components` di OSD, mai dentro la skin.
3. Il controllo riparte.

Le cartelle vengono ricordate per ogni skin e usate insieme: per esempio la copia dal box più il pacchetto della skin più il pacchetto di un plugin. I componenti della skin vengono proposti anche dall'autocompletamento, e gli attributi letti dai loro renderer non danno più avvisi.

### Esempio: Aglare su openATV

| Situazione | Errori | Avvisi |
| --- | --- | --- |
| Senza componenti della skin | 357 | 357 |
| Con la copia dal box | 45 | 322 |
| Più il pacchetto Aglare | 21 | 322 |

I 21 errori che restano vengono da plugin (`BP_PKT`, `FNCpuUge`, `EGPosterVod`...): se quei plugin non sono installati, quelle screen davvero non si aprirebbero.
