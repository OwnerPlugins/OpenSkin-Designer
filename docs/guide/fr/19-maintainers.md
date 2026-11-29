# 19. Pour les mainteneurs

Ce chapitre s'adresse à qui maintient OpenSkin Designer : catalogues, traductions, ce guide et la compilation.

## Catalogues

Les catalogues sont construits par GitHub Actions dans le dépôt public `OwnerPlugins/OpenSkin-Designer` et publiés dans la branche **`catalogs`**. OSD les télécharge depuis
`https://raw.githubusercontent.com/OwnerPlugins/OpenSkin-Designer/catalogs/`.

| Fichier | Rôle |
| --- | --- |
| `catalogs/images.json` | Les images : `id`, `name`, `repo`, `branch`, `path` facultatif, `plugins` |
| `catalogs/e2catalog.py` | Lit une arborescence de sources enigma2 et écrit son catalogue (JSON + Markdown) |
| `catalogs/build_catalogs.py` | Clone les sources listées dans `images.json` et construit tous les catalogues |
| `catalogs/e2compare.py` | Compare les catalogues (`compare.md`, `compare.json`) |
| `.github/workflows/catalogs.yml` | Lance la construction selon un horaire, à la main et sur les pull requests |

**Ajouter une image :** copiez une entrée de `images.json` et changez `id`, `name`, `repo`, `branch`. Si enigma2 est dans un sous-dossier du dépôt, définissez `path` (HD Satelit : `"path": "enigma2"`). Ouvrez une pull request : le workflow construit sans publier ; après la fusion il publie.

```json
{"id": "openspa", "name": "OpenSPA", "enabled": true,
 "repo": "https://github.com/OpenSPA/dvbapp2.git", "branch": "master", "plugins": []}
```

**Horaire :** la ligne `- cron: "17 3 1,15 * *"` de `catalogs.yml` lance la construction le 1er et le 15 de chaque mois à 03:17 UTC. À la main : **Actions → catalogs → Run workflow**.

**En local :** `python catalogs/build_catalogs.py --only openatv` construit dans `catalogs/out`.

Les demandes de **Suggest an image...** arrivent sous forme d'issues intitulées *Add image to the catalogs: ...*.

## Traductions

Chaque langue est un fichier `e2skinner2/languages/<Langue>.lng` avec une ligne par texte :

```
Texte anglais::Texte traduit
```

Un retour à la ligne dans un texte s'écrit `\n`. Une clé peut se terminer par `:` (`Error:::Erreur:`).

`tools/update_languages.py` (dépôt de développement) trouve les textes utilisés dans les sources (`GetTranslation("...")`, `T("...")`, rôles des profils de couleurs), ajoute les manquants à chaque fichier `.lng` et les traduit avec le cache `translation_cache.json` ou Google Traduction :

```
python tools/update_languages.py --dry-run          # ce qui manque
python tools/update_languages.py                    # mettre à jour toutes les langues
python tools/update_languages.py --only Deutsch.lng # une seule langue
```

Les lignes existantes ne sont jamais modifiées. Les textes dont les marqueurs (`{0}`) changeraient restent en anglais et sont listés à la fin.

## Ce guide

Le guide est en Markdown dans `docs/guide/<langue>/` du dépôt public, un fichier par chapitre. Pour le modifier, éditez le fichier sur GitHub et faites un commit.

Le workflow `.github/workflows/guide.yml` le transforme en PDF (`OpenSkinDesigner-Guide-<langue>.pdf`, un par dossier de langue) et les publie dans la branche **`guide`**. Dans OSD, **? → User guide** ouvre le guide en ligne et **? → User guide (PDF)** télécharge le dernier PDF à côté du programme et l'ouvre, il fonctionne donc ensuite aussi hors ligne. Les deux utilisent la langue du programme si cette traduction existe, sinon l'anglais.

Pour traduire : copiez `docs/guide/en` dans `docs/guide/<code>` et traduisez les fichiers ; le workflow construit aussi ce PDF. Ajoutez ensuite le code à la liste des langues du guide dans `fMain.cs`.

Les captures d'écran vont dans `docs/guide/images/` et s'appellent par `../images/nom.png`.

## Compilation et installateur

- Sources de développement : dépôt privé `OwnerPlugins/OpenSkinDeveloper`, dossier `e2skinner2` (.NET 10, WinForms, Windows uniquement).
- Publiez dans un dossier (`dotnet publish e2skinner2\OpenSkinDesigner.csproj -c Release -r win-x64 -o publish`), puis lancez le script Inno Setup `script.iss` pour créer l'installateur.
- La version est dans `OpenSkinDesigner.csproj` et `Properties/AssemblyInfo.cs` ; l'historique affiché dans À propos est dans `Frames/fAbout.cs`.
