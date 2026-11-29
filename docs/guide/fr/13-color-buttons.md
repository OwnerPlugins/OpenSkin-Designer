# 13. Color Buttons *(premium)*

Les touches rouge, verte, jaune et bleue apparaissent dans la plupart des screens. **Tools → Color Buttons...** définit leur aspect une fois et l'écrit dans les screens.

## Pourquoi OSD doit faire attention

Le code de chaque screen crée les touches de façons différentes :

| Créée dans le code comme | Doit s'écrire dans le skin comme |
| --- | --- |
| StaticText | `<widget source="key_red" render="Label" .../>` |
| Label ou Button | `<widget name="key_red" .../>` |

La mauvaise forme bloque le screen. OSD lit dans le catalogue de l'image la bonne forme pour chaque screen, et n'écrit que les touches que le code de ce screen crée.

## Étapes

1. Choisissez l'image dans Image Catalog.
2. Sélectionnez un screen dans l'arbre (ou non, pour travailler sur tous).
3. **Tools → Color Buttons...**.
4. Choisissez le **style** :
    - **Filled** : le texte sur la couleur ;
    - **Color bar under the text** : une barre colorée sous le texte ;
    - **Icon + text** : le fichier d'icône utilise `{color}`, par exemple `buttons/{color}.png` devient `buttons/red.png` ;
    - **Colored text only** : seulement le texte coloré.
5. Réglez **largeur**, **hauteur**, **espace entre les touches**, **marge gauche** et **basse**, **hauteur de barre**, **taille d'icône** et **police** (`Regular;24`). L'aperçu utilise les couleurs du skin.
6. Choisissez **où** : le screen sélectionné, ou tous les screens dont le code a des touches de couleur.
7. Laissez coché **Remove the key_red ... key_blue widgets already in those screens**, sinon les touches sont en double.
8. Appuyez sur **Write the buttons**.

**Save style** enregistre le style dans `osd_buttons.json`.

## Bon à savoir

- Les éléments générés sont entre deux commentaires, `<!-- osd:buttons begin -->` et `<!-- osd:buttons end -->`. Réécrire ne remplace qu'eux.
- Les couleurs sont des noms de rôles (`key_red`, `key_text`, `key_back`) : un profil de couleurs recolore aussi les touches.
- Les screens qui utilisent un `<panel>` pour leurs touches (Aglare le fait) auraient des touches en double : OSD indique combien de screens utilisent des panels, vérifiez-les.
- Annuler revient en arrière sur toute l'opération en une étape.
