# 18. Problèmes courants

| Ce que vous voyez | Que faire |
| --- | --- |
| « No catalogs on this PC yet » | **Tools → Image Catalog... → Download / Update** |
| « This catalog cannot be read » | Le fichier est abîmé : **Download / Update** à nouveau |
| « Choose the image first in Tools > Image Catalog » | Choisissez l'image dans Image Catalog |
| Échec du téléchargement | Vérifiez la connexion et l'adresse des catalogues ; réessayez plus tard |
| Beaucoup d'erreurs pour des renderers ou converters du skin (ex. Aglare*) | **Skin components...** dans la fenêtre de vérification ([chapitre 10](10-check-skin.md)) |
| Erreurs pour `BP_PKT`, `EGPosterVod`... | Ils appartiennent à des plugins : c'est normal si le plugin est installé sur le récepteur |
| « This element is no longer in the skin » | Vous l'avez modifié après la vérification : relancez-la |
| Un screen est dessiné sans fond | L'image de fond manque : OSD dessine un fond sombre à la place ; vérifiez le chemin de l'image |
| Une image ne s'affiche pas | Vérifiez le chemin : les chemins absolus du récepteur (`/usr/share/...`) sont cherchés dans le dossier `skins` et dans le dossier du skin |
| Une police semble fausse | Copiez le fichier de police dans le dossier `fonts`, ou définissez une **Fallback font** |
| Avertissement de résolution en collant | Le screen est plus grand que le skin ; redimensionnez-le ou utilisez **Convert Skin** |
| Le nouveau screen est allé dans un include | L'include (ou un de ses screens) était sélectionné : sélectionnez la ligne `skin`, ou faites glisser le screen à la racine |
| Le glisser-déposer ne démarre pas | Seuls les screens à la racine ou dans un include peuvent être déplacés, pas les widgets |
| Touches de couleur en double | Le screen utilise un `<panel>` pour ses touches : retirez l'un des deux, ou appuyez sur Annuler |
| Un menu premium indique « requires a premium license » | **Tools → License** |
| Le programme se comporte bizarrement après une mise à jour | Réglages et licence ont été sauvegardés dans un dossier de `%TEMP%` avant la mise à jour |
| Tout est magenta | Couleurs non trouvées : cherchez dans le journal l'include non trouvé |
| Le designer se bloque (curseur d'attente) | Ouvrez **? → Log → Open log file** : les dernières lignes indiquent le screen et l'élément en cours de dessin |
| « Missing fonts » dans la barre d'état | Copiez les fichiers de police listés dans le dossier `fonts` d'OSD ou du skin, puis rouvrez le skin |

## Journal

OSD écrit ce qu'il fait dans un journal (les lignes commencent par `[SKIN]`, `[COLORS]`, `[BUTTONS]`, `[COVERAGE]`...). Pour signaler un problème, joignez le journal et le skin.

Le journal est `%TEMP%\OpenSkinDesigner\log.txt` (la session précédente est dans `log.previous.txt`). **? → Log** choisit ce qui est écrit (Désactivé, Normal = erreurs et avertissements, Détaillé = lent) et ouvre le journal ou son dossier.

## Où trouver de l'aide

- Les issues du dépôt GitHub d'OpenSkin Designer.
- Le forum Linuxsat-support.com.
