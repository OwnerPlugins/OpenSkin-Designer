# 8. Colori, font e window style

## Colori (Settings → Colors)

L'editor dei colori elenca i `<colors>` di `skin.xml`:

- **Add**: nome + valore; il nome non deve esistere già.
- **Change**: aggiorna il colore selezionato.
- **Rename**: rinomina il colore; OSD può sostituire il nome nella skin.
- **Remove**: elimina il colore.
- **Palette**: sceglie il colore con il selettore di Windows.
- Le caselle e i cursori Rosso / Verde / Blu / Alfa regolano il valore.

### La trasparenza in Enigma2

I colori Enigma2 si scrivono `#aarrggbb`, dove **aa è la trasparenza**: `00` è opaco e `FF` è del tutto trasparente. È il contrario dei programmi di grafica.

| Valore | Risultato |
| --- | --- |
| `#00ffffff` | Bianco, opaco |
| `#80000000` | Nero, trasparente a metà |
| `#ff000000` | Invisibile |

Sei cifre (`#rrggbb`) vogliono dire opaco.

**Preferences → Add undefined color with '#'** aggiunge all'elenco i colori scritti a mano; **Do not replace colors beginning with '#'** li lascia come sono. **Fallback color** si usa quando un nome di colore non è definito.

Per colori che cambiano insieme (una versione scura e una chiara della skin), vedi [Color Profiles](12-color-profiles.md).

## Gradienti

Un gradiente si scrive `inizio[,centro],fine,direzione[,alphaBlend]`, con nomi di colori o valori `#aarrggbb`, per esempio `backgroundGradient="#00111318,#00090b0f,vertical"`.

Un gradiente può anche avere un nome in `<colors>` ed essere usato con quel nome:

```xml
<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>
...
<eLabel position="60,60" size="860,420" backgroundColor="FullNightPanel"/>
```

Il designer disegna i gradienti con nome su label, slider, progress e listbox, con 2 o 3 colori; un nome può puntare a un altro gradiente con nome. `alphaBlend` è accettato (l'anteprima non simula la fusione). Le parti trasparenti di un gradiente, come `transparent,surface,vertical`, appaiono trasparenti con **Alfa** attivo nella barra del designer, e scure con Alfa spento. Dove si può disegnare solo un colore pieno (sfondo di screen e widget) viene mostrato il primo colore. Anche gli sfondi delle screen vengono disegnati sfumati.

## Font (Settings → Fonts)

L'editor dei font elenca i `<fonts>` della skin: il file del font, il suo nome e la scala. OSD cerca i file dei font nella sua cartella `fonts`; anche i percorsi assoluti del decoder (`/usr/share/fonts/...`) vengono cercati lì, e piccole differenze nei nomi dei file (maiuscole, `_`, `-`) sono tollerate. **Preferences → Fallback font** si usa quando un font manca. Liberation Sans è inclusa in OSD e viene usata quando manca un file di font; la barra di stato elenca i file mancanti. Un font cambiato qui viene salvato nel file che lo definisce (`skin.xml` o un include).

## Window style (Settings → WindowStyles)

Il window style disegna la cornice e il titolo delle screen che li hanno, e dà i colori dei menu e delle liste disegnati dall'immagine stessa (`Background`, `LabelForeground`, `ListboxSelectedBackground`...). Qui modifichi bordi, font del titolo e colori.

I nomi cambiano tra le immagini: openATV usa i nomi nuovi (`Foreground`, `ListboxBackgroundSelected`), OpenPLi, OpenViX, OpenBH e teamBlue quelli vecchi (`LabelForeground`, `ListboxSelectedBackground`). I Color Profiles scrivono i nomi giusti per l'immagine scelta.

## Risoluzione (Settings → Resolution)

Mostra e cambia la risoluzione `<output>` della skin. Se la skin non ha una sezione `<output>`, OSD la crea. La risoluzione viene letta da `<output id="0">` anche se sta in un include; le altre uscite (display frontale) vengono ignorate.
