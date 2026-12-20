# 18. Problemi comuni

| Cosa vedi | Cosa fare |
| --- | --- |
| "No catalogs on this PC yet" | **Tools → Image Catalog... → Download / Update** |
| "This catalog cannot be read" | Il file è rovinato: **Download / Update** di nuovo |
| "Choose the image first in Tools > Image Catalog" | Scegli l'immagine in Image Catalog |
| Download non riuscito | Controlla la connessione e l'indirizzo dei cataloghi; riprova più tardi |
| Tanti errori per renderer o converter della skin (es. Aglare*) | **Skin components...** nella finestra del controllo ([capitolo 10](10-check-skin.md)) |
| Errori per `BP_PKT`, `EGPosterVod`... | Sono di plugin: va bene se il plugin è installato sul decoder |
| "This element is no longer in the skin" | L'hai cambiato dopo il controllo: ripeti il controllo |
| Una screen è disegnata senza sfondo | Manca l'immagine di sfondo: OSD disegna uno sfondo scuro al suo posto; controlla il percorso dell'immagine |
| Un'immagine non si vede | Controlla il percorso: i percorsi assoluti del decoder (`/usr/share/...`) vengono cercati nella cartella `skins` e nella cartella della skin |
| Un font sembra sbagliato | Copia il file del font nella cartella `fonts`, o imposta un **Fallback font** |
| Avviso di risoluzione incollando | La screen è più grande della skin; ridimensionala o usa **Convert Skin** |
| La nuova screen è finita in un include | Era selezionato l'include (o una sua screen): seleziona la riga `skin`, o trascina la screen nella radice |
| Il trascinamento non parte | Si trascinano solo le screen nella radice o in un include, non i widget |
| Tasti colorati doppi | La screen usa un `<panel>` per i tasti: togli uno dei due, o premi Annulla |
| Un menu premium dice "requires a premium license" | **Tools → License** |
| Il programma si comporta in modo strano dopo un aggiornamento | Prima dell'aggiornamento impostazioni e licenza sono state salvate in una cartella di backup in `%TEMP%` |
| È tutto magenta | Colori non trovati: cerca nel log l'include non trovato |
| Il designer si blocca (rotella) | Apri **? → Log → Open log file**: le ultime righe dicono quale screen ed elemento stava disegnando |
| "Missing fonts" nella barra di stato | Copia i file dei font elencati nella cartella `fonts` di OSD o della skin, poi riapri la skin |

## Log

OSD scrive quello che fa in un log (le righe iniziano con `[SKIN]`, `[COLORS]`, `[BUTTONS]`, `[COVERAGE]`...). Quando segnali un problema, allega il log e la skin.

Il log è `%TEMP%\OpenSkinDesigner\log.txt` (la sessione precedente è in `log.previous.txt`). **? → Log** sceglie quanto scrivere (Spento, Normale = errori e avvisi, Dettagliato = lento) e apre il log o la sua cartella.

## Dove chiedere aiuto

- Le issue sul repository GitHub di OpenSkin Designer.
- Il forum Linuxsat-support.com.
