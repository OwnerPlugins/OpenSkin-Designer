# 1. Premiers pas

## Installation

1. Téléchargez l'installateur `OpenSkinDesigner_Setup.exe` depuis les releases du dépôt, ou le zip avec les fichiers du programme.
2. Lancez l'installateur et gardez le dossier proposé, ou choisissez-en un autre.
3. Démarrez **OpenSkin Designer** depuis le menu Démarrer.

OSD fonctionne sous **Windows 10 et 11** (64 bits). Aucun runtime supplémentaire n'est nécessaire : tout est dans le dossier du programme.

Dans le dossier du programme, à côté de `OpenSkinDesigner.exe` :

| Dossier ou fichier | Contenu |
| --- | --- |
| `skins` | Les skins ouverts avec **File → Open** |
| `fonts` | Les polices utilisées pour dessiner les screens |
| `templates` | Les modèles XML du menu **Template** |
| `languages` | Les traductions (`*.lng`) |
| `catalogs` | Les catalogues d'images téléchargés avec **Image Catalog** |
| `skin_components` | Renderers et converters copiés depuis le récepteur |
| `license.lic` | Votre licence premium, après activation |

Vos réglages sont enregistrés dans `%AppData%\OpenSkinDesigner\settings.json`.

## Premier démarrage

1. OSD s'ouvre avec un designer vide.
2. Choisissez la langue dans **Settings → Preferences → Language**. Les menus changent tout de suite.
3. Ouvrez un skin avec **File → Open** (les skins du dossier `skins`) ou **File → Open skin from folder...** (n'importe quel dossier, même en réseau).
4. Choisissez l'image pour laquelle le skin est fait dans **Tools → Image Catalog...** (voir le [chapitre 9](09-image-catalog.md)). C'est facultatif, mais l'autocomplétion, la vérification du skin et les outils premium l'utilisent.

## Gratuit et premium

Presque tout OSD est gratuit. Certains outils demandent une licence premium : Screen Coverage, Color Profiles, Color Buttons, Telnet, import et export vers le récepteur, Skin Information et Skin Converter. La liste complète est dans le [sommaire](README.md#gratuit-et-premium-en-bref).

Pour activer une licence :

1. Ouvrez **Tools → License**.
2. Remplissez **Name**, **Email** et **Activation Key**, puis appuyez sur **Activate**.
3. La fenêtre À propos (**? → Information**) affiche alors *License: Premium*.

Pour obtenir une clé, contactez l'auteur (l'adresse est dans la fenêtre License).

## Mises à jour

**? → Check for updates** compare votre version avec la dernière sur GitHub. S'il existe une nouvelle version, OSD demande avant de mettre à jour, et copie d'abord `settings.json` et `license.lic` dans un dossier de sauvegarde du dossier temporaire.
