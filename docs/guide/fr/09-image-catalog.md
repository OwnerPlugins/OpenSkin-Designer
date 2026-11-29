# 9. Image Catalog

Chaque image Enigma2 (openATV, OpenPLi, ...) a sa propre liste de screens, widgets, renderers, converters et attributs de skin. Un **catalogue** est cette liste, lue dans le code source de l'image sur GitHub. Avec un catalogue, OSD sait ce que le récepteur acceptera.

## Choisir l'image

1. Ouvrez **Tools → Image Catalog...**.
2. La première fois, appuyez sur **Download / Update** : les catalogues sont enregistrés dans le dossier `catalogs` d'OSD.
3. Choisissez l'image dans la liste et appuyez sur **OK**.

Le choix est mémorisé. Choisissez **(none – use local Enigma2 sources)** pour revenir aux listes intégrées.

Images disponibles :

| Image | Sources |
| --- | --- |
| openATV | openatv/enigma2 + oe-alliance-plugins |
| OpenPLi | OpenPLi/enigma2 + enigma2-plugins |
| OpenViX | OpenViX/enigma2 |
| OpenBH | BlackHole/enigma2 |
| teamBlue | teamblue-e2/enigma2 |
| HD Satelit | monea-software/hdsatelit-enigma2 |
| OpenSPA | OpenSPA/dvbapp2 |

Les catalogues sont reconstruits automatiquement sur GitHub deux fois par mois. Appuyez de temps en temps sur **Download / Update** pour avoir les nouveaux.

## Ce que change le catalogue

| Où | Avec un catalogue |
| --- | --- |
| Autocomplétion | Seulement les attributs, renderers, converters et valeurs de cette image |
| Check Skin Against Image | Erreurs et avertissements pour cette image ([chapitre 10](10-check-skin.md)) |
| Screen Coverage | Quels screens de cette image le skin définit ([chapitre 11](11-screen-coverage.md)) |
| Color Profiles | Les noms de couleurs du window style de cette image ([chapitre 12](12-color-profiles.md)) |
| Color Buttons | La bonne forme de chaque touche pour chaque screen ([chapitre 13](13-color-buttons.md)) |

## Adresse des catalogues

La zone **Catalogs address** contient l'adresse web d'où viennent les catalogues. Gardez celle proposée, sauf si vous publiez vos propres catalogues.

## Proposer une image

Une image manque ?

1. Appuyez sur **Suggest an image...**.
2. Indiquez le nom, le dépôt GitHub, la branche et, si les sources enigma2 sont dans un sous-dossier, son nom. Vous pouvez coller un lien comme `https://github.com/OpenSPA/dvbapp2/tree/master/lib/python/Screens` : branche et sous-dossier se remplissent seuls.
3. Appuyez sur **Open the request** : une demande s'ouvre sur GitHub dans votre navigateur, prête à envoyer.

Le mainteneur ajoute l'image et la construction suivante des catalogues la publie pour tous.

> Pourquoi ne pas lire le catalogue depuis le récepteur ? Les récepteurs n'ont en général que des fichiers Python compilés (`.pyc`), illisibles. Les sources des équipes sur GitHub, elles, se lisent.
