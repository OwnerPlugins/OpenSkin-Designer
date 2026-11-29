# 4. L'albero della skin

L'albero a sinistra mostra la skin com'è nei file: la radice `skin`, poi i commenti, `colors`, `fonts`, `windowstyle`, le screen, e ogni include con le sue screen.

| Icona / testo | Significato |
| --- | --- |
| `screen - InfoBar` | Una screen; i suoi widget sono sotto |
| `include : skin_templates.xml` | Un file include; le sue screen sono sotto |
| `#comment ...` | Un commento XML |
| `colors`, `fonts`, `parameters` | Sezioni della skin |

Clicca un nodo per selezionarlo: il designer disegna la sua screen, il pannello Proprietà mostra gli attributi, la scheda Code mostra l'XML. Con il doppio clic:

- su un nodo **color** o **font** si apre l'editor dei colori o dei font;
- su un nodo **convert** si apre il Convert wizard;
- su un **widget** o una **screen** si passa alla scheda Code.

## Cercare

Scrivi nella casella **Search...** sopra l'albero per vedere solo i nodi il cui testo corrisponde. Svuota la casella per rivedere tutto l'albero.

## Aggiungere screen e panel

- **Add Screen** (o **Element → Screen**) crea `NewScreen` grande quanto la skin.
- La nuova screen va nel file su cui stai lavorando: nella radice di `skin.xml` se è selezionata la riga `skin` (o una sua screen), in un include se è selezionato l'include (o una sua screen). Una screen non viene mai creata dentro un'altra screen.
- Rinominala nel pannello Proprietà (`name`).

## Spostare le screen

**Trascinamento:**

1. Premi il mouse su una screen e trascinala.
2. La riga dove finirebbe si colora.
    - Lasciata **su un'altra screen**: si mette subito prima di quella.
    - Lasciata **sulla riga `skin` o su un include**: va in fondo a quel file.
    - Lasciata su un widget: conta come la screen del widget.
3. Dove non si può lasciare, il cursore mostra il divieto.

Una screen può passare da `skin.xml` a un include, o da un include all'altro. Se nel file di arrivo c'è già una screen con lo stesso nome, OSD non la sposta e te lo dice.

**Move Up / Move Down** spostano la screen selezionata di un posto, nella radice o dentro un include.

## Ordinare

- **Sort Screens** con la riga `skin` selezionata ordina le screen di `skin.xml`; con un include selezionato, le screen di quell'include; con una screen selezionata, i suoi elementi figli che hanno un nome.
- **Sort → Case sensitive / Case insensitive** sceglie come confrontare i nomi (maiuscole distinte o no).
- **Sort → Restore original** rimette l'ordine che le screen avevano all'apertura della skin.

## Eliminare

Seleziona un elemento e premi **Canc** (o **Delete Element**). Con **Settings → Experimental delete mode** l'albero mostra le caselle: spunta più elementi e premi **Canc** per eliminarli tutti insieme.

## Annulla e Ripeti

**Ctrl+Z** (Annulla) e **Ctrl+Y** (Ripeti) funzionano per spostamenti, ridimensionamenti, modifiche alle proprietà, aggiunte, eliminazioni, trascinamenti tra file e per le grandi operazioni premium (Apply to skin, Use roles in screens, Write the buttons), che contano ciascuna come un solo passo.

Dopo una di queste grandi operazioni l'albero viene ricostruito: la stessa screen viene riselezionata, ma le modifiche fatte *prima* non si possono più annullare una per una.
