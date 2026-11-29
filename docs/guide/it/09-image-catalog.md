# 9. Image Catalog

Ogni immagine Enigma2 (openATV, OpenPLi, ...) ha il suo elenco di screen, widget, renderer, converter e attributi della skin. Un **catalogo** è quell'elenco, letto dal codice sorgente dell'immagine su GitHub. Con un catalogo, OSD sa cosa accetterà il decoder.

## Scegliere l'immagine

1. Apri **Tools → Image Catalog...**.
2. La prima volta premi **Download / Update**: i cataloghi vengono salvati nella cartella `catalogs` di OSD.
3. Scegli l'immagine nell'elenco e premi **OK**.

La scelta viene ricordata. Scegli **(none – use local Enigma2 sources)** per tornare agli elenchi interni.

Immagini disponibili:

| Immagine | Sorgenti |
| --- | --- |
| openATV | openatv/enigma2 + oe-alliance-plugins |
| OpenPLi | OpenPLi/enigma2 + enigma2-plugins |
| OpenViX | OpenViX/enigma2 |
| OpenBH | BlackHole/enigma2 |
| teamBlue | teamblue-e2/enigma2 |
| HD Satelit | monea-software/hdsatelit-enigma2 |
| OpenSPA | OpenSPA/dvbapp2 |

I cataloghi vengono ricostruiti da soli su GitHub due volte al mese. Ogni tanto premi **Download / Update** per avere quelli nuovi.

## Cosa cambia con il catalogo

| Dove | Con un catalogo |
| --- | --- |
| Autocompletamento | Solo gli attributi, renderer, converter e valori di quell'immagine |
| Check Skin Against Image | Errori e avvisi per quell'immagine ([capitolo 10](10-check-skin.md)) |
| Screen Coverage | Quali screen di quell'immagine definisce la skin ([capitolo 11](11-screen-coverage.md)) |
| Color Profiles | I nomi dei colori del window style di quell'immagine ([capitolo 12](12-color-profiles.md)) |
| Color Buttons | La forma giusta di ogni tasto per ogni screen ([capitolo 13](13-color-buttons.md)) |

## Indirizzo dei cataloghi

La casella **Catalogs address** contiene l'indirizzo web da cui arrivano i cataloghi. Lascia quello proposto, a meno che tu pubblichi cataloghi tuoi.

## Suggerire un'immagine

Manca un'immagine?

1. Premi **Suggest an image...**.
2. Compila nome, repository GitHub, ramo e, se i sorgenti enigma2 sono in una sottocartella, il suo nome. Puoi incollare un link come `https://github.com/OpenSPA/dvbapp2/tree/master/lib/python/Screens`: ramo e sottocartella si compilano da soli.
3. Premi **Open the request**: nel browser si apre una richiesta su GitHub, pronta da inviare.

Chi mantiene il progetto aggiunge l'immagine e la costruzione successiva dei cataloghi la pubblica per tutti.

> Perché non leggere il catalogo dal decoder? I decoder di solito hanno solo i file Python compilati (`.pyc`), che non si possono leggere. I sorgenti dei team su GitHub sì.
