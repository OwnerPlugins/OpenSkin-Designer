# 7. L'onglet Code

L'onglet **Code** affiche le XML de l'élément sélectionné dans un éditeur avec coloration, numéros de ligne et repli.

## Modifier et appliquer

1. Sélectionnez un élément dans l'arbre ; son XML apparaît dans l'onglet Code.
2. Modifiez le XML.
3. Appuyez sur **Sync** pour appliquer. L'arbre et le designer se mettent à jour.

Si vous sélectionnez un autre nœud avec des modifications non appliquées, OSD demande d'abord (option **Show notification of unsaved changes in editor** dans Preferences).

**Edit Root** affiche tout le fichier avec chaque screen replié : pratique pour coller un bloc entre deux screens ou voir la structure.

## Rechercher

Tapez dans la zone **Search...** au-dessus de l'éditeur pour trouver un texte dans le code.

## Repli

Les boutons de repli ouvrent ou ferment tous les blocs, ou seulement les éléments à l'intérieur des screens.

## Coller des screens d'un autre skin

Si vous collez un screen plus grand que le skin (par exemple un screen FHD dans un skin HD), OSD vous avertit avec le nom du screen et sa taille. Le screen est appliqué quand même, mais une partie sera hors de la zone visible. Pour mettre à l'échelle des skins entiers, utilisez **Tools → Convert Skin** ([chapitre 15](15-converter.md)).

Les screens qui déclarent leur propre `resolution="..."` (openATV) sont vérifiés par rapport à celle-ci.

## Retour à la ligne

**Preferences → Word Wrap** renvoie à la ligne les lignes longues dans l'éditeur.
