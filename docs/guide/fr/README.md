# OpenSkin Designer – Guide de l'utilisateur

OpenSkin Designer (OSD) est un éditeur Windows de skins Enigma2. Vous voyez chaque écran (screen) du skin tel qu'il apparaîtra sur le récepteur, vous le modifiez à la souris ou en XML, et vous le vérifiez par rapport à l'image (openATV, OpenPLi, OpenViX, ...) pour laquelle il est fait.

OpenSkin Designer MOD est développé par **odem2014 (popking159)** et **Lululla**, qui a réalisé la plus grande partie du développement depuis la version 4.2.1. Il est basé sur OpenSkin Designer, une évolution d'e2skinner de schischu65. Ce guide concerne la version **5.2.0.0**. Pas besoin d'être skinner : chaque chapitre explique d'abord à quoi sert une fonction, puis les étapes.

> Les noms des menus et des boutons sont écrits comme dans la version anglaise du programme. Si vous utilisez OSD en français, vous les trouvez traduits, au même endroit.

## Sommaire

1. [Premiers pas](01-getting-started.md) – installation, premier démarrage, langue, gratuit et premium
2. [La fenêtre principale](02-main-window.md) – arbre, designer, onglet Code, propriétés
3. [Ouvrir, créer et enregistrer des skins](03-skins-and-files.md) – dossiers, includes, autres XML, sauvegardes
4. [L'arbre du skin](04-skin-tree.md) – screens, panels, includes, recherche, tri, glisser-déposer, annuler
5. [Le designer](05-designer.md) – zoom, règles, grille, marqueurs, widgets conditionnels, unités
6. [Modifier les éléments](06-editing-elements.md) – labels, pixmaps, widgets, panels, modèles, propriétés
7. [L'onglet Code](07-code-tab.md) – éditeur XML, recherche, appliquer les modifications, avertissement de résolution
8. [Couleurs, polices et window styles](08-colors-fonts-windowstyles.md) – les éditeurs classiques, la transparence
9. [Image Catalog](09-image-catalog.md) – choisir l'image, télécharger les catalogues, proposer une image
10. [Vérifier un skin](10-check-skin.md) – erreurs, avertissements, conseils, composants du skin
11. [Screen Coverage](11-screen-coverage.md) *(premium)* – ce qui manque, squelettes, Add to skin
12. [Color Profiles](12-color-profiles.md) *(premium)* – palette, rôles, profils, migrer un skin
13. [Color Buttons](13-color-buttons.md) *(premium)* – un seul style de touches pour tous les screens
14. [Travailler avec le récepteur](14-receiver.md) – FTP, Telnet, import et export
15. [Convertir un skin](15-converter.md) – HD, FHD, WQHD, UHD
16. [Préférences](16-preferences.md) – tous les réglages
17. [Raccourcis clavier](17-shortcuts.md)
18. [Problèmes courants](18-troubleshooting.md)
19. [Pour les mainteneurs](19-maintainers.md) – catalogues, traductions, guide, compilation
20. [Historique des versions](20-changelog.md)

## Gratuit et premium en bref

| Fonction | Gratuit | Premium |
| --- | --- | --- |
| Designer, arbre, onglet Code, couleurs, polices, window styles | Oui | Oui |
| Image Catalog, autocomplétion pour l'image choisie | Oui | Oui |
| Check Skin Against Image, composants du skin | Oui | Oui |
| Glisser-déposer des screens, annuler | Oui | Oui |
| Screen Coverage, squelettes, Add to skin | – | Oui |
| Color Profiles, migration des couleurs vers les rôles | – | Oui |
| Color Buttons | – | Oui |
| Telnet, import et export vers le récepteur, Skin Information, Skin Converter | – | Oui |

## Quelques termes

- **Skin** : le dossier avec `skin.xml`, ses fichiers include, ses images et ses polices.
- **Screen** : un `<screen>` du skin, par exemple `InfoBar` ou `ChannelSelection`.
- **Image** : la distribution Enigma2 installée sur le récepteur (openATV, OpenPLi, ...). Chaque image a des screens, widgets et attributs un peu différents.
- **Include** : un fichier XML chargé par `skin.xml` avec `<include filename="..."/>`.

## Crédits

- **Lululla** – mainteneur d'OpenSkin Designer MOD ; la plus grande partie du développement de la 4.2.1 à la 5.2 (.NET 10, convertisseur, includes, modèles, Telnet, licence, catalogues d'images et les outils de ce guide).
- **odem2014 / popking159** – OpenSkin Designer MOD, dégradés et masques de coins arrondis (4.2.0).
- **Humaxx** – versions 3.2.3 à 3.3 (langues, mode de suppression, notifications, nombreuses corrections).
- **Scrounger** – versions 3.2.0 à 3.2.2 (convertisseurs, polices, listes, images).
- **Jason Hood** – MOD 3.1 (prise en charge des includes et des panels, polices alias).
- **kitte888** – 3.2.6.6 (dégradés, coins arrondis).
- **schischu65** – e2skinner, le programme d'origine (2009).
- Les équipes Enigma2 (openATV, OpenPLi, OpenViX, OpenBH, teamBlue, HD Satelit, OpenSPA) – les sources publiques d'où viennent les catalogues.
- Les utilisateurs de Linuxsat-support.com – tests et retours.

L'historique complet de chaque version est dans le [README du dépôt](../../../README.md#changelog).
