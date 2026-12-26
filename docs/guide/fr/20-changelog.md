# 20. Historique des versions

## 5.2.2.7 – par Lululla

**Nouveautés**

- Grilles et listes horizontales dessinées en tuiles (`listOrientation` grid/orGrid, horizontal/orHorizontal) : `itemWidth`, `itemHeight`, `itemSpacing`, `itemSpacingX/Y` ; avant, elles étaient dessinées comme des listes verticales.
- La tuile sélectionnée est agrandie avec `selectionZoom` (openATV « 20 » = +20 %, OpenViX/OpenBH « 115 » = 115 %).
- Carrousel OpenViX/OpenBH : `carousel`, `carouselFocus`, `carouselZoom`, `carouselCenterWidth/Height`, emplacements vides sans `enableWrapAround`, horizontal et vertical.
- En-têtes de liste OpenViX/OpenBH : un en-tête d'exemple avec `headerHeight`, `headerBackgroundColor`, `headerForegroundColor`, `headerFont`, `headerHalign/Valign`, `headerTextOffset` et la ligne (bottom, top, split, none).
- OpenPLi/teamBlue : couleurs foreground/background NotCrypted, Crypted, Encrypted.
- HDSatelit : `selectionBackgroundColor`/`selectionForegroundColor` et un cadre autour de la ligne sélectionnée (`itemBorderWidthSelected`/`ColorSelected`).
- Les 7 images (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, OpenSPA, HDSatelit) : 0 attribut manquant et 0 valeur inconnue dans les catalogues.

**Corrections**

- Widgets conditionnels, mode Default : le `Invert` de `ConditionalShowHide` était ignoré (« Encrypted » et « Free to air » se superposaient).
- Le texte de substitution d'un widget sans texte d'exemple (p. ex. `session.Event_Now`) tient sur une ligne au lieu de passer à la ligne dans les petits widgets.
- Listes : la ligne sélectionnée prend ses couleurs de fond et de texte dans le skin (avant, seulement dans les propriétés : texte jaune).
- La mise à jour lit `version.txt` et le zip directement dans OwnerPlugins/OpenSkin-Designer.

## 5.2.2.6 – par Lululla

**Corrections**

- Les screens des fichiers inclus sont de nouveau modifiables : les changements de l'onglet Code, le déplacement des widgets, les propriétés et Annuler sont appliqués et enregistrés dans le fichier inclus (avant, rien n'était enregistré et le designer n'affichait que le fond).
- Appliquer l'onglet Code sur un nœud include modifie le fichier inclus et garde la ligne `<include>` dans skin.xml.
- Les listes avec TemplatedMultiContent sans attribut `itemHeight` utilisent la hauteur de ligne du template ("itemHeight": 75 ou "default": (75, [...])), comme Enigma2.

## 5.2.2.5 – par Lululla

**Nouveautés**

- La résolution est lue aussi dans les includes (`<output id="0">`, comme dans MetrixHD `skin_base.xml`) ; les sorties de l'afficheur en façade sont ignorées. **Convert Skin** change la résolution dans chaque fichier qui la définit.
- Les polices sont lues dans tous les includes ; les modifications sont enregistrées dans le fichier qui définit la police. Liberation Sans est fournie avec OSD comme police de remplacement de l'aperçu, et la barre d'état liste les fichiers de police manquants.
- Les couleurs dégradées nommées utilisées comme fond de screen sont dessinées en dégradé.
- Les includes conditionnels (`conditional`) sont marqués **[?]** dans l'arbre, avec une info-bulle.
- Les includes sont trouvés même si le dossier du skin a un autre nom (noté dans le journal).
- Journal dans `%TEMP%\OpenSkinDesigner\log.txt` : **? → Log** règle le niveau (Désactivé / Normal / Détaillé) et ouvre le journal ou son dossier. Si le designer se bloque, le journal indique quel élément était en cours de dessin.
- Bordersets openATV en couleurs : `<color pos="bpTop" color="..." thickness="..."/>` dans `bsWindow` et `bsListboxEntry`.
- openATV : Slider et Progress circulaires (`orCircular`, `orClockwise`, `orCounterClockwise`, `ringWidth`) et toutes les orientations des barres (`orHorizontal`, `orLeftToRight`, `orRightToLeft`, `orVertical`, `orTopToBottom`, `orBottomToTop`).
- Les noms d'attributs actuels et anciens sont lus tous les deux (`horizontalAlignment`/`halign`, `verticalAlignment`/`valign`, `alphaTest`/`alphatest`, `valueFont`/`secondFont`, `scrollbarForegroundColor`/`scrollbarSliderForegroundColor`...) ; le nom du fichier est gardé à l'enregistrement.
- Labels : `padding` (aussi `textPadding`/`textOffset`), `textBorderColor` + `textBorderWidth`, `tabWidth`. Tous les widgets : `widgetBorderColor` + `widgetBorderWidth`.
- Listes : `backgroundColorEven` / `backgroundColorOdd` (`backgroundColorRows`), `spacing` + `spacingColor`, `backgroundGradientSelected` ; `scrollbarMode` `showOnDemandShrink` et `showLeft...`.
- Images : toutes les valeurs `scale` d'Enigma2 et `alphaBlend`.

**Corrections**

- Le designer ne se bloque plus avec le curseur d'attente sur les screens avec des bordures de liste de taille 0 (p. ex. BundesligaWQHD).
- Le Slider n'écrit plus `orientation="vertical"`, qu'Enigma2 n'accepte pas.
- Les images sans `scale` ne sont plus étirées : taille naturelle, coupée au widget, comme sur le récepteur.
- Traductions allemande et italienne complétées.

## 5.2.2.4 – par Lululla

**Corrections**

- Les couleurs des fichiers inclus (aussi les includes imbriqués) sont chargées : PLi-FullNight `theme.xml`, MetrixHD `skin_base.xml` (plus de fonds magenta).

## 5.2.2.2 – par Lululla

**Corrections**

- Les dégradés des labels non transparents étaient recouverts d'un remplissage noir lors du dessin du texte ; ils sont visibles maintenant.
- Aperçu de l'alpha : dans Enigma2 l'alpha est inversé (`00` = opaque, `FF` = transparent) ; avec *Alpha* actif, les couleurs opaques étaient invisibles et `transparent` était noir.
- Les propriétés des dégradés ne provoquent plus d'erreur avec les dégradés nommés.
- Les couleurs par défaut des labels (texte blanc, fond transparent) suivent l'alpha d'Enigma2.

## 5.2.2.0 – par Lululla

**Nouveautés**

- Dégradés nommés : une couleur de `<colors>` dont la valeur est un dégradé (`<color name="FullNightPanel" value="backgroundTop,surface,vertical"/>`) est dessinée en dégradé partout où un label, slider, barre de progression ou listbox utilise son nom. 2 ou 3 couleurs ; un dégradé peut renvoyer à un autre dégradé nommé.
- Les dégradés avec l'option `alphaBlend` à la fin sont acceptés.

**Corrections**

- Un dégradé nommé utilisé là où seule une couleur unie peut être dessinée affiche sa première couleur au lieu du magenta.

## 5.2.1.0 – par Lululla

**Nouveautés**

- Reload Skin on the Box : le skin se recharge sans redémarrer Enigma2, grâce au plugin compagnon OSD Skin Reload (installé par FTP à la première utilisation). Sur OpenViX et OpenBH, le plugin redémarre l'interface.
- Export : envoyer seulement les fichiers nouveaux ou modifiés (listés, avec sauvegarde des fichiers remplacés) ou tout le skin avec sauvegarde.
- L'export propose d'enregistrer les modifications et s'arrête si l'éditeur de code a des modifications non appliquées.
- Save as text dans Check Skin Against Image et Screen Coverage.
- Vérification du skin : couleurs et polices non définies dans `skin.xml` ni dans aucun include ; `<colors>` / `<fonts>` dans un screen.
- Les catalogues d'images listent les couleurs et polices des skins par défaut de l'image.

**Corrections**

- L'export n'échoue plus avec *Access denied* quand Samba refuse de renommer le dossier ; les fichiers en lecture seule sont aussi écrasés.
- L'export avertit quand le skin ouvert est déjà celui du partage du récepteur.

## 5.2.0.0 – par Lululla

**Nouveautés**

- Image Catalog : choisissez l'image pour laquelle le skin est fait (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA). Les catalogues sont construits depuis les sources GitHub des équipes et téléchargés avec Download / Update.
- L'autocomplétion et les listes de valeurs suivent l'image choisie.
- Check Skin Against Image : erreurs, avertissements et conseils ; le double-clic mène à l'élément.
- Composants du skin : renderers et converters propres au skin depuis des dossiers locaux ou le récepteur (FTP), plusieurs dossiers ensemble.
- Screen Coverage *(premium)* : quels screens de l'image le skin définit ; squelettes et Add to skin.
- Color Profiles *(premium)* : palette, rôles et profils ; Apply to skin écrit `<colors>` et le window style pour l'image ; Use roles in screens migre les couleurs existantes.
- Color Buttons *(premium)* : un seul style de touches écrit dans les screens sous la forme qu'attend le code de chaque screen.
- Glisser-déposer des screens dans l'arbre ; Move Up / Down aussi dans les includes, avec Annuler.
- Suggest an image : ouvre une demande toute prête sur GitHub.
- Guide de l'utilisateur (ce document) en ligne et en PDF depuis le menu **?**.

**Corrections**

- Un nouveau screen n'est jamais créé dans un autre screen ; dans un include il est ajouté en mémoire, avec Annuler.
- Annuler ne relit plus les includes depuis le disque : les modifications non enregistrées des includes sont conservées.
- Annuler en une étape pour Apply to skin, Use roles in screens et Write the buttons ; après Annuler le même screen est resélectionné et redessiné.
- Avertissement quand un screen collé est plus grand que la résolution du skin ; demande Enregistrer / Continuer / Annuler pour les modifications non enregistrées.
- Traductions des textes avec retours à la ligne.

## 5.1.1.6 – par Lululla

- Fond de secours : fond sombre uni quand l'image de fond manque.
- Chemins des bordures : aussi cherchés dans `./skins/skin_default/screens/`.
- Les images manquantes ou abîmées ne bloquent plus le dessin.
- Les noms de bordure vides sont ignorés.

## 5.1.1.5 – par Lululla

- L'arbre se reconstruit après les modifications XML dans l'onglet Code.
- Modification des fichiers include : l'arbre se reconstruit après leur enregistrement, en gardant la sélection.

Versions plus anciennes, jusqu'à e2skinner de schischu65 (2009) : voir le [README du dépôt](../../../README.md#changelog).
