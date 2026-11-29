# 20. Historique des versions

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
