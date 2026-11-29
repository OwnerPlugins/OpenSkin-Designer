# 2. La finestra principale

La finestra ha quattro parti.

| Parte | Dove | A cosa serve |
| --- | --- | --- |
| **Albero della skin** | a sinistra | Ogni elemento della skin: screen, panel, include, colori, font, widget |
| **Designer** | al centro, scheda *Designer* | La screen selezionata disegnata come sul decoder; sposti e ridimensioni con il mouse |
| **Code** | al centro, scheda *Code* | L'XML dell'elemento selezionato, con evidenziazione e ripiegamento |
| **Proprietà** | a sinistra, sotto l'albero | Gli attributi dell'elemento selezionato (posizione, dimensione, colori, font...) |

## Barre degli strumenti

La barra principale, da sinistra a destra:

| Pulsante | Azione |
| --- | --- |
| Exit | Chiude OSD |
| New / Open / Save | Crea, apre e salva una skin |
| Add Label / Add Pixmap / Add Widget | Aggiunge un elemento alla screen selezionata |
| Delete Element | Elimina l'elemento selezionato |
| Undo / Redo | Annulla o ripete l'ultima modifica |
| Hide Root | Nasconde o mostra il pannello dell'albero, per avere più spazio per il designer |
| Edit Root | Mostra tutto il file nella scheda Code, con le screen ripiegate |
| Add Include | Aggiunge un `<include>` alla skin |
| Add Screen / Add Panel | Crea una nuova screen o un nuovo panel |
| Move Up / Move Down | Sposta la screen selezionata di un posto |
| Sort Screens | Ordina le screen alfabeticamente (vedi menu **Sort**) |
| Telnet | Apre la finestra Telnet *(premium)* |

La barra del designer (sopra il designer) è spiegata nel [capitolo 5](05-designer.md).

## Menu

| Menu | Contenuto |
| --- | --- |
| **File** | New, Open, Open skin from folder, Open other XML from same folder, Open Screen, Import Screen, Save, Save As |
| **Edit** | Undo, Redo, elimina |
| **Element** | Aggiungi screen, panel, label, pixmap, widget, include; Add OpenATV Element; Create New Include File |
| **Template** | Inserisce XML pronto dalla cartella `templates` |
| **Settings** | Preferences, Colors, Fonts, Resolution, WindowStyles, opzioni |
| **Sort** | Case sensitive, Case insensitive, Restore original |
| **Tools** | Convert Skin, Telnet Commands, Import/Export Skin, Skin Information, Image Catalog, Check Skin Against Image, Screen Coverage, Color Profiles, Color Buttons, License |
| **Units** | Pixels, Millimeters, Centimeters, Inches (per righelli e proprietà) |
| **?** | Information (About), Check for updates, Keyboard Shortcuts, User guide |

## Barra di stato

La barra in basso mostra la griglia (*Grid: Off* o il passo in pixel) e brevi messaggi sull'ultima azione.
