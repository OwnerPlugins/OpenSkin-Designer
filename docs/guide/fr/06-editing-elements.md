# 6. Modifier les éléments

## Ajouter un élément

Sélectionnez un screen, puis :

| Commande | Ajoute |
| --- | --- |
| **Add Label** | `<eLabel>` – texte fixe ou rectangle coloré |
| **Add Pixmap** | `<ePixmap>` – une image fixe |
| **Add Widget** | `<widget>` – contenu rempli par le code (`name=` ou `source=` + `render=`) |
| **Add Panel** | `<panel>` – un groupe réutilisable, ou une référence à un autre screen |
| **Element → Add OpenATV Element** | Éléments openATV prêts à l'emploi |
| Menu **Template** | Vos propres morceaux de XML du dossier `templates` |

### Modèles

Placez des fichiers `.xml` dans le dossier `templates` d'OSD (le dossier se change dans Preferences). Chaque fichier apparaît dans le menu **Template** ; le choisir insère son XML dans le screen sélectionné. Exemples utiles : une horloge, une barre de progression, une liste avec votre style habituel.

## Le panneau Propriétés

Sous l'arbre, le panneau Propriétés liste les attributs de l'élément sélectionné. Changez une valeur et appuyez sur Entrée : le designer se met à jour aussitôt.

- **position** et **size** : nombres (`100,50`) ou formes Enigma2 comme `center`, `e-20` (20 depuis le bord droit/bas), `fill`.
- **Couleurs** : un nom de couleur de `<colors>` ou `#aarrggbb`.
- **Polices** : `Nom;taille`, par exemple `Regular;24`.

### Autocomplétion

Les noms et valeurs d'attributs sont proposés depuis une liste :

- Avec une image choisie dans **Image Catalog**, la liste correspond exactement à ce que cette image accepte : noms d'attributs, noms de renderers et converters, valeurs acceptées (par exemple les valeurs de `scrollbarMode` diffèrent entre openATV et OpenPLi). Les renderers et converters propres au skin ([chapitre 10](10-check-skin.md)) sont proposés aussi.
- Sans image, OSD utilise sa liste openATV intégrée, complétée par un `skin.py` local s'il en trouve un.
- **Preferences → Show attribute list** et **Use full attribute list** règlent cette liste.

## Attributs utiles

| Attribut | Exemple | Effet |
| --- | --- | --- |
| `shadowColor`, `shadowOffset` | `shadowColor="#00000000" shadowOffset="2,2"` | Ombre du texte |
| `wrap` | `wrap="ellipsis"` | Coupe le texte long avec … |
| `fontScale` | `fontScale="size;30"` | Change la taille de la police |
| `lineHeight` | `lineHeight="1.8"` | Interligne |
| `entryFontScale` | `entryFontScale="size;30"` | Taille de police des entrées de liste |
| `separatorLineColor`, `separatorLineSize` | | Lignes entre les éléments d'une liste |
| `sliderPixmap` | | Image du curseur d'un slider |

Toutes les images n'acceptent pas tous les attributs : [Check Skin Against Image](10-check-skin.md) indique ceux que l'image choisie ne connaît pas.

## L'assistant Convert

Double-cliquez sur un nœud `<convert>` pour modifier le type de converter et son argument, avec la liste des valeurs que le converter accepte.
