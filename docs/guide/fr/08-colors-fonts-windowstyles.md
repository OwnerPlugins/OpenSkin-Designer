# 8. Couleurs, polices et window styles

## Couleurs (Settings → Colors)

L'éditeur de couleurs liste les `<colors>` de `skin.xml` :

- **Add** : nom + valeur ; le nom ne doit pas déjà exister.
- **Change** : met à jour la couleur sélectionnée.
- **Rename** : renomme la couleur ; OSD peut remplacer le nom dans le skin.
- **Remove** : supprime la couleur.
- **Palette** : choisit la couleur avec le sélecteur de Windows.
- Les zones et curseurs Rouge / Vert / Bleu / Alpha règlent la valeur.

### La transparence dans Enigma2

Les couleurs Enigma2 s'écrivent `#aarrggbb`, où **aa est la transparence** : `00` est opaque et `FF` totalement transparent. C'est l'inverse des logiciels de graphisme.

| Valeur | Résultat |
| --- | --- |
| `#00ffffff` | Blanc, opaque |
| `#80000000` | Noir, à moitié transparent |
| `#ff000000` | Invisible |

Six chiffres (`#rrggbb`) signifient opaque.

**Preferences → Add undefined color with '#'** ajoute à la liste les couleurs écrites à la main ; **Do not replace colors beginning with '#'** les laisse telles quelles. **Fallback color** est utilisée quand un nom de couleur n'est pas défini.

Pour des couleurs qui changent ensemble (une version sombre et une claire du skin), voir [Color Profiles](12-color-profiles.md).

## Dégradés

Un dégradé s'écrit `début[,milieu],fin,direction[,alphaBlend]`, avec des noms de couleurs ou des valeurs `#aarrggbb`, par exemple `backgroundGradient="#00111318,#00090b0f,vertical"`.

Un dégradé peut aussi recevoir un nom dans `<colors>` et être utilisé par ce nom :

```xml
<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>
...
<eLabel position="60,60" size="860,420" backgroundColor="FullNightPanel"/>
```

Le designer dessine les dégradés nommés sur les labels, sliders, barres de progression et listbox, avec 2 ou 3 couleurs ; un nom peut renvoyer à un autre dégradé nommé. `alphaBlend` est accepté (l'aperçu ne simule pas le mélange). Les parties transparentes d'un dégradé, comme `transparent,surface,vertical`, apparaissent transparentes quand **Alpha** est actif dans la barre du designer, et sombres quand il est désactivé. Là où seule une couleur unie peut être dessinée (fond des screens et widgets), la première couleur est affichée. Les fonds des screens sont aussi dessinés en dégradé.

## Polices (Settings → Fonts)

L'éditeur de polices liste les `<fonts>` du skin : le fichier de police, son nom et son échelle. OSD cherche les fichiers de police dans son dossier `fonts` ; les chemins absolus du récepteur (`/usr/share/fonts/...`) y sont aussi recherchés, et les petites différences de noms de fichiers (majuscules, `_`, `-`) sont tolérées. **Preferences → Fallback font** est utilisée quand une police manque. Liberation Sans est fournie avec OSD et sert quand un fichier de police manque ; la barre d'état liste les fichiers manquants. Une police modifiée ici est enregistrée dans le fichier qui la définit (`skin.xml` ou un include).

## Window styles (Settings → WindowStyles)

Le window style dessine le cadre et le titre des screens qui en ont un, et donne les couleurs des menus et listes dessinés par l'image elle-même (`Background`, `LabelForeground`, `ListboxSelectedBackground`...). Modifiez ici les bordures, la police du titre et les couleurs.

Les noms diffèrent selon les images : openATV utilise les nouveaux noms (`Foreground`, `ListboxBackgroundSelected`), OpenPLi, OpenViX, OpenBH et teamBlue les anciens (`LabelForeground`, `ListboxSelectedBackground`). Les Color Profiles écrivent les bons noms pour l'image choisie.

## Résolution (Settings → Resolution)

Affiche et change la résolution `<output>` du skin. Si le skin n'a pas de section `<output>`, OSD la crée. La résolution est lue dans `<output id="0">` même s'il est dans un include ; les autres sorties (afficheur en façade) sont ignorées.
