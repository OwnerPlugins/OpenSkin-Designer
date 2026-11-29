# 1. Primi passi

## Installazione

1. Scarica l'installer `OpenSkinDesigner_Setup.exe` dalle release del repository, oppure lo zip con i file del programma.
2. Avvia l'installer e tieni la cartella proposta, o scegline un'altra.
3. Avvia **OpenSkin Designer** dal menu Start.

OSD funziona su **Windows 10 e 11** (64 bit). Non servono runtime aggiuntivi: è tutto nella cartella del programma.

Nella cartella del programma, accanto a `OpenSkinDesigner.exe`, trovi:

| Cartella o file | Cos'è |
| --- | --- |
| `skins` | Le skin che apri con **File → Open** |
| `fonts` | I font usati per disegnare le screen |
| `templates` | I template XML del menu **Template** |
| `languages` | Le traduzioni (`*.lng`) |
| `catalogs` | I cataloghi delle immagini scaricati con **Image Catalog** |
| `skin_components` | Renderer e converter copiati dal decoder |
| `license.lic` | La tua licenza premium, dopo l'attivazione |

Le impostazioni sono salvate in `%AppData%\OpenSkinDesigner\settings.json`.

## Primo avvio

1. OSD si apre con il designer vuoto.
2. Scegli la lingua in **Settings → Preferences → Language**. I menu cambiano subito.
3. Apri una skin con **File → Open** (le skin nella cartella `skins`) o **File → Open skin from folder...** (qualsiasi cartella, anche in rete).
4. Scegli l'immagine per cui è fatta la skin in **Tools → Image Catalog...** (vedi il [capitolo 9](09-image-catalog.md)). È facoltativo, ma l'autocompletamento, il controllo della skin e gli strumenti premium la usano.

## Gratis e premium

Quasi tutto OSD è gratis. Alcuni strumenti richiedono una licenza premium: Screen Coverage, Color Profiles, Color Buttons, Telnet, import ed export verso il decoder, Skin Information e Skin Converter. L'elenco completo è nell'[indice](README.md#gratis-e-premium-in-breve).

Per attivare una licenza:

1. Apri **Tools → License**.
2. Compila **Name**, **Email** e **Activation Key**, poi premi **Activate**.
3. La finestra About (**? → Information**) mostra *License: Premium*.

Per avere una chiave contatta l'autore (l'indirizzo è nella finestra License).

## Aggiornamenti

**? → Check for updates** confronta la tua versione con l'ultima su GitHub. Se c'è una versione nuova, OSD chiede prima di aggiornare e copia `settings.json` e `license.lic` in una cartella di backup nella cartella temporanea.
