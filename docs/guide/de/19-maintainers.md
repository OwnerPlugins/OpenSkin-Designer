# 19. Für Betreuer

Dieses Kapitel ist für alle, die OpenSkin Designer betreuen: Kataloge, Übersetzungen, dieses Handbuch und den Build.

## Kataloge

Die Kataloge werden von GitHub Actions im öffentlichen Repository `OwnerPlugins/OpenSkin-Designer` erstellt und im Branch **`catalogs`** veröffentlicht. OSD lädt sie von
`https://raw.githubusercontent.com/OwnerPlugins/OpenSkin-Designer/catalogs/`.

| Datei | Aufgabe |
| --- | --- |
| `catalogs/images.json` | Die Images: `id`, `name`, `repo`, `branch`, optional `path`, `plugins` |
| `catalogs/e2catalog.py` | Liest einen enigma2-Quellbaum und schreibt seinen Katalog (JSON + Markdown) |
| `catalogs/build_catalogs.py` | Klont die in `images.json` gelisteten Quellen und erstellt alle Kataloge |
| `catalogs/e2compare.py` | Vergleicht die Kataloge (`compare.md`, `compare.json`) |
| `.github/workflows/catalogs.yml` | Startet den Build zeitgesteuert, von Hand und bei Pull Requests |

**Ein Image hinzufügen:** Kopieren Sie einen Eintrag von `images.json` und ändern Sie `id`, `name`, `repo`, `branch`. Liegt enigma2 in einem Unterordner des Repositorys, setzen Sie `path` (HD Satelit: `"path": "enigma2"`). Öffnen Sie einen Pull Request: Der Workflow baut ohne zu veröffentlichen; nach dem Merge veröffentlicht er.

```json
{"id": "openspa", "name": "OpenSPA", "enabled": true,
 "repo": "https://github.com/OpenSPA/dvbapp2.git", "branch": "master", "plugins": []}
```

**Zeitplan:** Die Zeile `- cron: "17 3 1,15 * *"` in `catalogs.yml` startet den Build am 1. und 15. jedes Monats um 03:17 UTC. Von Hand: **Actions → catalogs → Run workflow**.

**Lokal:** `python catalogs/build_catalogs.py --only openatv` baut nach `catalogs/out`.

Anfragen über **Suggest an image...** kommen als Issues mit dem Titel *Add image to the catalogs: ...*.

## Übersetzungen

Jede Sprache ist eine Datei `e2skinner2/languages/<Sprache>.lng` mit einer Zeile pro Text:

```
Englischer Text::Übersetzter Text
```

Ein Zeilenumbruch im Text wird `\n` geschrieben. Ein Schlüssel darf auf `:` enden (`Error:::Fehler:`).

`tools/update_languages.py` (Entwicklungs-Repository) findet die in den Quellen verwendeten Texte (`GetTranslation("...")`, `T("...")`, Rollen der Farbprofile), ergänzt die fehlenden in jeder `.lng`-Datei und übersetzt sie mit dem Cache `translation_cache.json` oder Google Übersetzer:

```
python tools/update_languages.py --dry-run          # was fehlt
python tools/update_languages.py                    # alle Sprachen aktualisieren
python tools/update_languages.py --only Deutsch.lng # eine Sprache
```

Vorhandene Zeilen werden nie geändert. Texte, deren Platzhalter (`{0}`) sich ändern würden, bleiben englisch und werden am Ende aufgelistet.

## Dieses Handbuch

Das Handbuch liegt als Markdown in `docs/guide/<Sprache>/` des öffentlichen Repositorys, eine Datei pro Kapitel. Zum Ändern die Datei auf GitHub bearbeiten und committen.

Der Workflow `.github/workflows/guide.yml` macht daraus PDFs (`OpenSkinDesigner-Guide-<Sprache>.pdf`, eines pro Sprachordner) und veröffentlicht sie im Branch **`guide`**. In OSD öffnet **? → User guide** das Online-Handbuch, und **? → User guide (PDF)** lädt das neueste PDF neben das Programm und öffnet es, später also auch offline. Beide nutzen die Sprache des Programms, wenn diese Übersetzung existiert, sonst Englisch.

Zum Übersetzen: `docs/guide/en` nach `docs/guide/<Code>` kopieren und die Dateien übersetzen; der Workflow baut auch dieses PDF. Danach den Code in die Liste der Handbuchsprachen in `fMain.cs` eintragen.

Bildschirmfotos kommen nach `docs/guide/images/` und werden als `../images/name.png` eingebunden.

## Build und Installer

- Entwicklungsquellen: privates Repository `OwnerPlugins/OpenSkinDeveloper`, Ordner `e2skinner2` (.NET 10, WinForms, nur Windows).
- In einen Ordner veröffentlichen (`dotnet publish e2skinner2\OpenSkinDesigner.csproj -c Release -r win-x64 -o publish`), dann das Inno-Setup-Skript `script.iss` ausführen, um den Installer zu erstellen.
- Die Version steht in `OpenSkinDesigner.csproj` und `Properties/AssemblyInfo.cs`; die im Info-Fenster gezeigte Versionsgeschichte in `Frames/fAbout.cs`.
