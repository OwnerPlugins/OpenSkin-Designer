# 16. Préférences

**Settings → Preferences**.

| Réglage | Rôle |
| --- | --- |
| **Language** | Langue du programme |
| **Auto-save (minutes)** | Enregistre le skin toutes les N minutes (0 = désactivé) |
| **Grid size (pixels)** | Pas de la grille au démarrage (se change aussi avec **G**) |
| **Templates folder** | Dossier du menu **Template** (par défaut `templates`) |
| **Network skin path (UNC)** | Dossier des skins du récepteur ([chapitre 14](14-receiver.md)) |
| **Rootfs folder** | Une copie du système de fichiers d'un récepteur ; OSD y cherche `skin.py` et les images |
| **Enigma2 source folder** | Sources Enigma2 locales, utilisées quand aucun catalogue n'est choisi |
| **Fallback font** | Police utilisée quand une police du skin manque |
| **Fallback color** | Couleur utilisée quand un nom de couleur n'est pas défini |
| **Add undefined color with '#'** | Les couleurs écrites à la main sont ajoutées à la liste des couleurs |
| **Do not replace colors beginning with '#'** | Laisse telles quelles les couleurs écrites à la main |
| **Word Wrap** | Retour à la ligne dans l'onglet Code |
| **Show notification of unsaved changes** | Demande avant de perdre des modifications non enregistrées |
| **Show notification of unsaved changes in editor** | Demande avant de quitter des modifications non appliquées de l'onglet Code |
| **Use full attribute list** | Propose tous les attributs connus dans l'autocomplétion |
| **Show attribute list** | Affiche la liste d'autocomplétion |
| **Experimental delete mode** | Cases à cocher dans l'arbre pour supprimer plusieurs éléments |

L'adresse des catalogues et l'image choisie dans Image Catalog, les dossiers de composants du skin et les réglages FTP et Telnet sont enregistrés dans le même fichier de réglages (`%AppData%\OpenSkinDesigner\settings.json`).
