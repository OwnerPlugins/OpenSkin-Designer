# 11. Screen Coverage *(premium)*

**Tools → Screen Coverage...** répond à la question : *quels screens de l'image mon skin dessine-t-il, et lesquels apparaîtraient avec l'aspect par défaut ou sans skin ?* Il faut une image choisie dans Image Catalog.

## Le résumé

La ligne du haut donne le pourcentage de screens de l'image que le skin définit, et combien sont faits, utilisent l'aspect par défaut de l'image ou n'ont aucun skin.

## Filtres

| Filtre | Affiche |
| --- | --- |
| To do | Les screens absents du skin (aspect par défaut + sans skin) |
| No skin at all | Les screens qui s'afficheraient sans graphisme |
| Default look of the image | Les screens qui fonctionnent mais n'ont pas votre style |
| Done | Les screens que le skin définit |
| Not used | Les screens du skin que cette image ne cherche jamais (screens d'aide, autres images, plugins) |
| All | Tout |

**Include plugin screens** et **Include front panel (LCD) screens** ajoutent ces screens au comptage.

## États

- **Done** : le skin a un screen avec un des noms que le code cherche.
- **Default look** : l'image a son propre skin par défaut pour ce screen.
- **No skin** : rien du tout.

Un screen a souvent plusieurs noms : enigma2 les essaie dans l'ordre (par exemple `ChannelSelection_PIG`, puis `ChannelSelection`). La liste les montre tous, dans cet ordre.

## Squelettes et Add to skin

Sélectionnez un screen pour voir à droite un **squelette** : un `<screen>` avec le bon nom, une taille adaptée à votre skin, et tous les widgets que le code attend, disposés dans une grille simple, avec les touches de couleur en bas.

- **Add to skin** le place à la fin de la racine du skin et le sélectionne dans l'arbre ; la liste passe au screen suivant. Vous pouvez appuyer plusieurs fois de suite. Déplacez ensuite le screen où vous voulez (glisser-déposer).
- **Copy skeleton** copie le XML, si vous préférez le coller vous-même.
- **Save as text...** enregistre tout le résultat dans un fichier `.txt`, screen par screen et groupé par état (manquants, fallback, couverts).

Annuler retire un screen ajouté.
