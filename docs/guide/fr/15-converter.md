# 15. Convertir un skin *(premium)*

**Tools → Convert Skin...** crée une copie du skin dans une autre résolution : HD 1280x720, FHD 1920x1080, WQHD 2560x1440 ou UHD 3840x2160.

## Étapes

1. Ouvrez le skin.
2. **Tools → Convert Skin...**.
3. Choisissez la **résolution cible** et donnez un nom au skin converti.
4. Cochez **Rescale images** pour redimensionner aussi les images PNG, JPG, BMP et GIF.
5. Choisissez les **fichiers à convertir** : tous les fichiers XML du dossier du skin sont listés ; `skin.xml` est toujours converti. Sans fichier coché, tous sont convertis.
6. Lancez. La barre d'état montre l'étape, le fichier et la progression ; **Cancel** arrête à tout moment.

La conversion : copie les fichiers du skin → convertit `skin.xml` → convertit les includes choisis → redimensionne les images. Le skin converti s'ouvre à la fin.

## Règles et catégories

Ce qui est mis à l'échelle est décidé par des **règles**, regroupées en **catégories** (Polices, Bordures, Coins arrondis, ...).

- Cochez ou décochez une **catégorie** pour activer ou désactiver toutes ses règles.
- **Add Category** / **Edit Category** / **Remove Category** : vos propres catégories (celles par défaut sont protégées).
- **Add Rule** : nom, attribut XML et **mode d'échelle**. **Edit Rule** / **Remove Rule** s'appliquent à vos règles.
- **Select All** / **Deselect All** activent ou désactivent toutes les règles.

Exemple : une règle pour l'attribut `itemHeight` avec le mode d'échelle vertical rend les lignes des listes plus hautes en passant de HD à FHD.
