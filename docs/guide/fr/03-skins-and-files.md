# 3. Ouvrir, créer et enregistrer des skins

## Ouvrir un skin

| Commande | Quand l'utiliser |
| --- | --- |
| **File → Open** | Un skin dans le dossier `skins` d'OSD |
| **File → Open skin from folder...** | Un skin n'importe où : autre disque, partage réseau, dépôt cloné |
| **File → Open other XML from same folder...** | Un autre XML du même skin, par exemple `skin_alt.xml` |
| **File → Open Screen** | Un seul screen enregistré dans son propre fichier XML |
| **File → Import Screen** | Copie dans le skin ouvert les screens d'un fichier XML (tous sont importés) |

À l'ouverture, OSD lit `skin.xml` et tous les fichiers qu'il inclut, et les affiche dans l'arbre. La barre de titre indique le nom du skin et sa résolution, par exemple *Aglare-FHD – 1920x1080*.

## Créer un nouveau skin

1. **File → New** (ou le bouton *Create new skin*).
2. Choisissez la résolution : 1280x720 (HD), 1366x768, 1920x1080 (FHD), 2560x1440 (WQHD), 3840x2160 (UHD) ou 1920x2160.
3. Donnez un nom au skin. OSD crée le dossier `skins\<nom>` avec un `skin.xml` de base et l'ouvre. Si le dossier existe, il demande avant d'écraser.

## Les fichiers include

Les gros skins répartissent leurs screens sur plusieurs fichiers :

```xml
<skin>
  <include filename="skin_templates.xml"/>
  <screen name="InfoBar" ...> ... </screen>
</skin>
```

- Un include apparaît dans l'arbre comme **include : nom du fichier**, avec ses screens en dessous.
- Sélectionnez un include pour voir son contenu dans l'onglet Code ; **Sync** écrit la modification dans le fichier include.
- **Element → Create New Include File** crée un include vide et l'ajoute au skin.
- **Clic droit sur un screen → Create Include** déplace les screens sélectionnés dans un nouveau fichier include.
- **Clic droit → Expand all** ouvre tous les includes.
- Les screens d'un include se modifient comme les autres (onglet Code, designer, propriétés, Annuler) ; les changements sont enregistrés dans le fichier inclus.
- Un include avec `conditional="..."` est marqué **[?]** en or : Enigma2 ne le charge que si le screen ou le plugin nommé existe ; OSD le charge toujours.
- Si le chemin d'un include nomme un autre dossier de skin (le skin a été renommé), OSD cherche le fichier dans le skin ouvert et écrit un avertissement dans le journal.
- Couleurs, polices, window styles et résolution sont lus dans tous les includes, dans le même ordre qu'Enigma2 : la dernière définition gagne.

Les modifications des includes restent en mémoire jusqu'à l'enregistrement, comme celles de `skin.xml`.

## Enregistrer

- **File → Save** (ou le bouton Save) écrit `skin.xml` **et tous les fichiers include** ouverts dans l'arbre.
- **File → Save As** enregistre le skin sous un autre nom.
- Si vous fermez ou ouvrez un autre skin avec des modifications non enregistrées, OSD demande : **Oui** = enregistrer et continuer, **Non** = continuer sans enregistrer, **Annuler** = rester.
- L'**Auto-save** (Preferences) peut enregistrer toutes les quelques minutes.

OSD garde aussi des copies de sauvegarde des fichiers qu'il réécrit dans le dossier du skin ; les anciennes sauvegardes peuvent être nettoyées.

## Fichiers ajoutés par OSD au dossier du skin

| Fichier | Écrit par | Utilisé par Enigma2 ? |
| --- | --- | --- |
| `osd_colors.json` | Color Profiles | Non, ignoré |
| `osd_buttons.json` | Color Buttons | Non, ignoré |

Vous pouvez les supprimer ; vous perdez seulement les profils ou le style de touches enregistrés.
