# 7. La scheda Code

La scheda **Code** mostra l'XML dell'elemento selezionato in un editor con evidenziazione, numeri di riga e ripiegamento.

## Modificare e applicare

1. Seleziona un elemento nell'albero; il suo XML compare nella scheda Code.
2. Modifica l'XML.
3. Premi **Sync** per applicare. Albero e designer si aggiornano.

Se selezioni un altro nodo con modifiche non applicate, OSD chiede prima (opzione **Show notification of unsaved changes in editor** nelle Preferences).

**Edit Root** mostra tutto il file con ogni screen ripiegata: comodo per incollare un blocco tra due screen o per vedere la struttura.

## Cercare

Scrivi nella casella **Search...** sopra l'editor per trovare un testo nel codice.

## Ripiegare

I pulsanti di ripiegamento aprono o chiudono tutti i blocchi, o solo gli elementi dentro le screen.

## Incollare screen da un'altra skin

Se incolli una screen più grande della skin (per esempio una screen FHD in una skin HD), OSD ti avvisa con il nome della screen e la sua dimensione. La screen viene applicata comunque, ma una parte resterà fuori dall'area visibile. Per scalare skin intere usa **Tools → Convert Skin** ([capitolo 15](15-converter.md)).

Le screen che dichiarano una loro `resolution="..."` (openATV) vengono controllate rispetto a quella.

## A capo automatico

**Preferences → Word Wrap** manda a capo le righe lunghe nell'editor.
