# 15. Convertire una skin *(premium)*

**Tools → Convert Skin...** crea una copia della skin a un'altra risoluzione: HD 1280x720, FHD 1920x1080, WQHD 2560x1440 o UHD 3840x2160.

## Passi

1. Apri la skin.
2. **Tools → Convert Skin...**.
3. Scegli la **risoluzione di destinazione** e dai un nome alla skin convertita.
4. Spunta **Rescale images** per ridimensionare anche le immagini PNG, JPG, BMP e GIF.
5. Scegli i **file da convertire**: sono elencati tutti i file XML della cartella della skin; `skin.xml` viene sempre convertito. Se non spunti nessun file, vengono convertiti tutti.
6. Avvia. La barra di stato mostra il passo, il file e l'avanzamento; **Cancel** interrompe in qualsiasi momento.

La conversione: copia i file della skin → converte `skin.xml` → converte gli include scelti → ridimensiona le immagini. Alla fine la skin convertita si apre da sola.

## Regole e categorie

Cosa viene scalato lo decidono le **regole**, raggruppate in **categorie** (Font, Bordi, Corner radius, ...).

- Spunta o togli la spunta a una **categoria** per accendere o spegnere tutte le sue regole.
- **Add Category** / **Edit Category** / **Remove Category**: le tue categorie (quelle predefinite sono protette).
- **Add Rule**: nome, attributo XML e **modo di scala**. **Edit Rule** / **Remove Rule** valgono per le tue regole.
- **Select All** / **Deselect All** accendono o spengono tutte le regole.

Esempio: una regola per l'attributo `itemHeight` con il modo di scala verticale rende più alte le righe delle liste passando da HD a FHD.
