# 12. Color Profiles *(premium)*

Les Color Profiles permettent de décider des couleurs de tout le skin en un seul endroit, et de passer d'une version à l'autre (Sombre, Clair, Bleu...) sans toucher aux screens.

## Trois idées

| | Ce que c'est | Exemple |
| --- | --- | --- |
| **Palette** | Couleurs nommées | `grey950 = #10151b23`, `blue500 = #001e88e5` |
| **Rôles** | À quoi sert une couleur | Fond du screen, Texte, Ligne sélectionnée, Touche rouge... |
| **Profils** | Quelle couleur reçoit chaque rôle | Dark : Background = grey950 ; Light : Background = grey100 |

Les screens utilisent les **noms des rôles** (`foregroundColor="Foreground"`), donc changer de profil change tout le skin.

## Ouvrir et modifier

1. Ouvrez le skin, puis **Tools → Color Profiles...**.
2. Choisissez le profil en haut (Dark et Light pour commencer), ou **New**, **Copy**, **Rename**, **Delete**.
3. **Palette** (à gauche) : **Add**, **Edit** (ou double-clic), **Remove**. **From the skin** importe toutes les couleurs du `<colors>` du skin.
4. **Roles** (à droite) : sélectionnez un rôle et choisissez sa couleur :
    - **From the palette** : une des couleurs de la palette ;
    - **By hand** : tapez `#aarrggbb` ou appuyez sur **Pick...**, et réglez la transparence (0 = opaque).
5. **Save** enregistre les profils dans `osd_colors.json` à côté de `skin.xml`.

## Rôles

| Groupe | Rôles (nom de couleur écrit dans le skin) |
| --- | --- |
| Screen | Background, Foreground, ForegroundSecondary, TitleForeground, TitleBackground |
| Listes | ListBackground, ListForeground, ListSelectedBackground, ListSelectedForeground, ListMarkedBackground, ListMarkedForeground |
| Lignes | Border, ScrollbarForeground, ScrollbarBackground |
| Touches | key_red, key_green, key_yellow, key_blue, key_text, key_back |
| État | StatusOk, StatusWarning, StatusError |

## Apply to skin

**Apply to skin** écrit le profil sélectionné :

- un `<color name="<rôle>" value="..."/>` par rôle dans `<colors>` ;
- les couleurs du window style reliées aux rôles, avec les noms de l'image choisie (nouveaux noms sur openATV, anciens ailleurs ; sur openATV les anciens noms qui entreraient en conflit sont retirés).

Avant d'écraser des couleurs qui existent déjà avec une autre valeur, OSD les liste et demande. Annuler revient en arrière sur toute l'opération en une étape. Enregistrez le skin pour la garder.

## Utiliser les rôles dans un skin existant

Un skin existant (par exemple Aglare) utilise ses propres noms dans les screens (`black1`, `white1`, `#101010`), donc un profil seul n'y change rien. **Use roles in screens...** le migre :

1. La fenêtre liste chaque couleur utilisée par les screens, combien de fois, et l'attribut où elle apparaît le plus.
2. OSD propose un rôle pour les plus probables (le `backgroundColor` le plus utilisé → Background, `foregroundColorSelected` → Selected row text...). Modifiez-les : sélectionnez une ou plusieurs couleurs et choisissez le rôle en dessous. **(leave as is)** garde une couleur telle quelle.
3. Une note jaune avertit quand deux couleurs différentes reçoivent le même rôle (elles deviendront identiques).
4. **Replace in the screens** :
    - le profil prend les valeurs actuelles pour les rôles choisis, donc le skin reste identique ;
    - les couleurs des rôles sont écrites ;
    - les screens reçoivent les noms des rôles.

Dès lors, changer la couleur d'un rôle et appuyer sur **Apply to skin** recolore tous les screens qui l'utilisaient. Les dégradés et listes de couleurs (`foregroundColors="a,b"`) ne sont pas modifiés. Annuler revient en arrière sur tout en une étape.

Conseil : essayez d'abord sur une copie du skin.
