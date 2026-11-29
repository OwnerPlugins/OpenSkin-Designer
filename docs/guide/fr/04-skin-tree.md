# 4. L'arbre du skin

L'arbre de gauche montre le skin tel qu'il est dans les fichiers : la racine `skin`, puis les commentaires, `colors`, `fonts`, `windowstyle`, les screens, et chaque include avec ses screens.

| Icône / texte | Signification |
| --- | --- |
| `screen - InfoBar` | Un screen ; ses widgets sont en dessous |
| `include : skin_templates.xml` | Un fichier include ; ses screens sont en dessous |
| `#comment ...` | Un commentaire XML |
| `colors`, `fonts`, `parameters` | Sections du skin |

Cliquez sur un nœud pour le sélectionner : le designer dessine son screen, le panneau Propriétés montre ses attributs, l'onglet Code son XML. Double-clic :

- sur un nœud **color** ou **font** : ouvre l'éditeur de couleurs ou de polices ;
- sur un nœud **convert** : ouvre l'assistant Convert ;
- sur un **widget** ou un **screen** : passe à l'onglet Code.

## Rechercher

Tapez dans la zone **Search...** au-dessus de l'arbre pour n'afficher que les nœuds dont le texte correspond. Videz la zone pour revoir tout l'arbre.

## Ajouter des screens et des panels

- **Add Screen** (ou **Element → Screen**) crée `NewScreen` à la taille du skin.
- Le nouveau screen va dans le fichier sur lequel vous travaillez : à la racine de `skin.xml` si la ligne `skin` (ou un de ses screens) est sélectionnée, dans un include si l'include (ou un de ses screens) est sélectionné. Un screen n'est jamais créé dans un autre screen.
- Renommez-le dans le panneau Propriétés (`name`).

## Déplacer des screens

**Glisser-déposer :**

1. Appuyez sur un screen avec la souris et faites-le glisser.
2. La ligne où il arriverait est mise en surbrillance.
    - Déposé **sur un autre screen** : il se place juste avant.
    - Déposé **sur la ligne `skin` ou sur un include** : il va à la fin de ce fichier.
    - Déposé sur un widget : cela compte comme le screen du widget.
3. Là où ce n'est pas permis, le curseur affiche une interdiction.

Un screen peut passer de `skin.xml` à un include, ou d'un include à un autre. Si le fichier de destination a déjà un screen du même nom, OSD ne le déplace pas et vous le signale.

**Move Up / Move Down** déplacent le screen sélectionné d'une place, à la racine ou dans un include.

## Trier

- **Sort Screens** avec la ligne `skin` sélectionnée trie les screens de `skin.xml` ; avec un include, les screens de cet include ; avec un screen, ses éléments enfants qui ont un nom.
- **Sort → Case sensitive / Case insensitive** choisit la façon de comparer les noms (majuscules distinguées ou non).
- **Sort → Restore original** remet l'ordre qu'avaient les screens à l'ouverture du skin.

## Supprimer

Sélectionnez un élément et appuyez sur **Suppr** (ou **Delete Element**). Avec **Settings → Experimental delete mode**, l'arbre affiche des cases : cochez plusieurs éléments et appuyez sur **Suppr** pour tous les supprimer.

## Annuler et Refaire

**Ctrl+Z** (Annuler) et **Ctrl+Y** (Refaire) fonctionnent pour les déplacements, redimensionnements, changements de propriétés, ajouts, suppressions, glisser-déposer entre fichiers, et pour les grosses opérations premium (Apply to skin, Use roles in screens, Write the buttons), qui comptent chacune pour une seule étape.

Après l'une de ces grosses opérations, l'arbre est reconstruit : le même screen est resélectionné, mais les modifications faites *avant* ne peuvent plus être annulées une par une.
