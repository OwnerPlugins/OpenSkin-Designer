# 2. La fenêtre principale

La fenêtre a quatre parties.

| Partie | Où | Rôle |
| --- | --- | --- |
| **Arbre du skin** | à gauche | Chaque élément du skin : screens, panels, includes, couleurs, polices, widgets |
| **Designer** | au centre, onglet *Designer* | Le screen sélectionné dessiné comme sur le récepteur ; déplacer et redimensionner à la souris |
| **Code** | au centre, onglet *Code* | Le XML de l'élément sélectionné, avec coloration et repli |
| **Propriétés** | à gauche, sous l'arbre | Les attributs de l'élément sélectionné (position, taille, couleurs, police...) |

## Barres d'outils

La barre principale, de gauche à droite :

| Bouton | Action |
| --- | --- |
| Exit | Ferme OSD |
| New / Open / Save | Crée, ouvre et enregistre un skin |
| Add Label / Add Pixmap / Add Widget | Ajoute un élément au screen sélectionné |
| Delete Element | Supprime l'élément sélectionné |
| Undo / Redo | Annule ou refait la dernière modification |
| Hide Root | Masque ou affiche le panneau de l'arbre, pour agrandir le designer |
| Edit Root | Affiche tout le fichier dans l'onglet Code, screens repliés |
| Add Include | Ajoute un `<include>` au skin |
| Add Screen / Add Panel | Crée un nouveau screen ou panel |
| Move Up / Move Down | Déplace le screen sélectionné d'une place |
| Sort Screens | Trie les screens par ordre alphabétique (voir menu **Sort**) |
| Telnet | Ouvre la fenêtre Telnet *(premium)* |

La barre du designer (au-dessus du designer) est expliquée au [chapitre 5](05-designer.md).

## Menus

| Menu | Contenu |
| --- | --- |
| **File** | New, Open, Open skin from folder, Open other XML from same folder, Open Screen, Import Screen, Save, Save As |
| **Edit** | Undo, Redo, supprimer |
| **Element** | Ajouter screen, panel, label, pixmap, widget, include ; Add OpenATV Element ; Create New Include File |
| **Template** | Insère du XML prêt à l'emploi depuis le dossier `templates` |
| **Settings** | Preferences, Colors, Fonts, Resolution, WindowStyles, options |
| **Sort** | Case sensitive, Case insensitive, Restore original |
| **Tools** | Convert Skin, Telnet Commands, Import/Export Skin, Skin Information, Image Catalog, Check Skin Against Image, Screen Coverage, Color Profiles, Color Buttons, License |
| **Units** | Pixels, Millimeters, Centimeters, Inches (pour les règles et les propriétés) |
| **?** | Information (À propos), Check for updates, Keyboard Shortcuts, User guide |

## Barre d'état

La barre du bas affiche la grille (*Grid: Off* ou le pas en pixels) et de courts messages sur la dernière action.
