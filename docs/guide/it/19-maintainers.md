# 19. Per chi mantiene il progetto

Questo capitolo è per chi mantiene OpenSkin Designer: cataloghi, traduzioni, questa guida e la build.

## Cataloghi

I cataloghi sono costruiti da GitHub Actions nel repository pubblico `OwnerPlugins/OpenSkin-Designer` e pubblicati nel ramo **`catalogs`**. OSD li scarica da
`https://raw.githubusercontent.com/OwnerPlugins/OpenSkin-Designer/catalogs/`.

| File | Ruolo |
| --- | --- |
| `catalogs/images.json` | Le immagini: `id`, `name`, `repo`, `branch`, `path` facoltativo, `plugins` |
| `catalogs/e2catalog.py` | Legge un albero di sorgenti enigma2 e scrive il suo catalogo (JSON + Markdown) |
| `catalogs/build_catalogs.py` | Clona i sorgenti elencati in `images.json` e costruisce tutti i cataloghi |
| `catalogs/e2compare.py` | Confronta i cataloghi (`compare.md`, `compare.json`) |
| `.github/workflows/catalogs.yml` | Esegue la costruzione a orario, a mano e sulle pull request |

**Aggiungere un'immagine:** copia una voce di `images.json` e cambia `id`, `name`, `repo`, `branch`. Se enigma2 è in una sottocartella del repository, imposta `path` (HD Satelit: `"path": "enigma2"`). Apri una pull request: il workflow costruisce senza pubblicare; dopo il merge pubblica.

```json
{"id": "openspa", "name": "OpenSPA", "enabled": true,
 "repo": "https://github.com/OpenSPA/dvbapp2.git", "branch": "master", "plugins": []}
```

**Orario:** la riga `- cron: "17 3 1,15 * *"` in `catalogs.yml` esegue la costruzione il 1° e il 15 di ogni mese alle 03:17 UTC. A mano: **Actions → catalogs → Run workflow**.

**In locale:** `python catalogs/build_catalogs.py --only openatv` costruisce in `catalogs/out`.

Le richieste di **Suggest an image...** arrivano come issue intitolate *Add image to the catalogs: ...*.

## Traduzioni

Ogni lingua è un file `e2skinner2/languages/<Lingua>.lng` con una riga per testo:

```
Testo inglese::Testo tradotto
```

Un a capo dentro un testo si scrive `\n`. Una chiave può finire con `:` (`Error:::Errore:`).

`tools/update_languages.py` (repository di sviluppo) trova i testi usati nei sorgenti (`GetTranslation("...")`, `T("...")`, ruoli dei profili colore), aggiunge quelli mancanti a ogni file `.lng` e li traduce con la cache `translation_cache.json` o con Google Traduttore:

```
python tools/update_languages.py --dry-run          # cosa manca
python tools/update_languages.py                    # aggiorna tutte le lingue
python tools/update_languages.py --only Deutsch.lng # una lingua
```

Le righe esistenti non vengono mai cambiate. I testi i cui segnaposto (`{0}`) cambierebbero restano in inglese e vengono elencati alla fine.

## Questa guida

La guida è in Markdown in `docs/guide/<lingua>/` del repository pubblico, un file per capitolo. Per cambiarla, modifica il file su GitHub e fai commit.

Il workflow `.github/workflows/guide.yml` la trasforma in PDF (`OpenSkinDesigner-Guide-<lingua>.pdf`, uno per cartella di lingua) e li pubblica nel ramo **`guide`**. In OSD, **? → User guide** apre la guida online e **? → User guide (PDF)** scarica l'ultimo PDF accanto al programma e lo apre, così funziona anche senza rete le volte dopo. Entrambi scelgono la lingua del programma, se quella traduzione esiste, altrimenti l'inglese.

Per tradurre: copia `docs/guide/en` in `docs/guide/<codice>` e traduci i file; il workflow costruisce anche quel PDF. Poi aggiungi il codice all'elenco delle lingue della guida in `fMain.cs`.

Le schermate vanno in `docs/guide/images/` e si richiamano come `../images/nome.png`.

## Build e installer

- Sorgenti di sviluppo: repository privato `OwnerPlugins/OpenSkinDeveloper`, cartella `e2skinner2` (.NET 10, WinForms, solo Windows).
- Pubblica in una cartella (`dotnet publish e2skinner2\OpenSkinDesigner.csproj -c Release -r win-x64 -o publish`), poi esegui lo script Inno Setup `script.iss` per creare l'installer.
- La versione è in `OpenSkinDesigner.csproj` e `Properties/AssemblyInfo.cs`; il changelog mostrato in About è in `Frames/fAbout.cs`.
