# 12. Color Profiles *(premium)*

I Color Profiles ti fanno decidere i colori di tutta la skin in un solo posto, e passare da una versione all'altra (Scura, Chiara, Blu...) senza toccare le screen.

## Tre idee

| | Cos'è | Esempio |
| --- | --- | --- |
| **Palette** | Colori con un nome | `grey950 = #10151b23`, `blue500 = #001e88e5` |
| **Ruoli** | A cosa serve un colore | Sfondo della screen, Testo, Riga selezionata, Tasto rosso... |
| **Profili** | Quale colore riceve ogni ruolo | Dark: Background = grey950; Light: Background = grey100 |

Le screen usano i **nomi dei ruoli** (`foregroundColor="Foreground"`), quindi cambiando profilo cambia tutta la skin.

## Aprire e modificare

1. Apri la skin, poi **Tools → Color Profiles...**.
2. Scegli il profilo in alto (Dark e Light per cominciare), oppure **New**, **Copy**, **Rename**, **Delete**.
3. **Palette** (a sinistra): **Add**, **Edit** (o doppio clic), **Remove**. **From the skin** porta dentro tutti i colori del `<colors>` della skin.
4. **Roles** (a destra): seleziona un ruolo e scegli il suo colore:
    - **From the palette**: uno dei colori della palette;
    - **By hand**: scrivi `#aarrggbb` o premi **Pick...**, e regola la trasparenza (0 = opaco).
5. **Save** salva i profili in `osd_colors.json` accanto a `skin.xml`.

## Ruoli

| Gruppo | Ruoli (nome del colore scritto nella skin) |
| --- | --- |
| Screen | Background, Foreground, ForegroundSecondary, TitleForeground, TitleBackground |
| Liste | ListBackground, ListForeground, ListSelectedBackground, ListSelectedForeground, ListMarkedBackground, ListMarkedForeground |
| Linee | Border, ScrollbarForeground, ScrollbarBackground |
| Tasti | key_red, key_green, key_yellow, key_blue, key_text, key_back |
| Stato | StatusOk, StatusWarning, StatusError |

## Apply to skin

**Apply to skin** scrive il profilo selezionato:

- un `<color name="<ruolo>" value="..."/>` per ruolo in `<colors>`;
- i colori del window style collegati ai ruoli, con i nomi dell'immagine scelta (nomi nuovi su openATV, vecchi sulle altre; su openATV i nomi vecchi che andrebbero in conflitto vengono tolti).

Prima di sovrascrivere colori che esistono già con un altro valore, OSD li elenca e chiede. Annulla riporta indietro tutta l'operazione in un passo. Salva la skin per tenerla.

## Usare i ruoli in una skin esistente

Una skin esistente (per esempio Aglare) usa nelle screen nomi suoi (`black1`, `white1`, `#101010`), quindi un profilo da solo lì non cambia niente. **Use roles in screens...** la migra:

1. La finestra elenca tutti i colori che le screen usano, quante volte, e l'attributo in cui compaiono di più.
2. OSD propone un ruolo per i più probabili (il `backgroundColor` più usato → Background, `foregroundColorSelected` → Selected row text...). Cambiali: seleziona uno o più colori e scegli il ruolo sotto. **(leave as is)** lascia un colore com'è.
3. Una nota gialla avvisa quando due colori diversi ricevono lo stesso ruolo (diventeranno uguali).
4. **Replace in the screens**:
    - il profilo prende i valori attuali per i ruoli scelti, quindi la skin resta uguale;
    - i colori dei ruoli vengono scritti;
    - le screen ricevono i nomi dei ruoli.

Da quel momento, cambiando il colore di un ruolo e premendo **Apply to skin** si ricolorano tutte le screen che lo usavano. Gradienti e liste di colori (`foregroundColors="a,b"`) non vengono toccati. Annulla riporta indietro tutto in un passo.

Consiglio: prova prima su una copia della skin.
