# 14. Travailler avec le récepteur

Certains outils communiquent avec le récepteur par le réseau. Configurez-les une fois.

## Réglages réseau

1. **File → Open**, puis **Configure** (dans la partie réseau de la fenêtre).
2. Renseignez :
    - **Network path** : le dossier des skins du récepteur en chemin réseau Windows (UNC), par exemple `\\192.168.1.78\root\usr\share\enigma2` ;
    - **Telnet** : hôte, port (23), utilisateur, mot de passe ;
    - **FTP** : hôte, port (21), utilisateur, mot de passe.

Sur la plupart des récepteurs l'utilisateur est `root`. Le partage réseau doit être activé sur le récepteur (Samba).

## Ouvrir des skins depuis le récepteur *(premium)*

Avec un chemin réseau défini, les skins du récepteur apparaissent dans la liste de **File → Open** à côté des skins locaux.

## Import et export *(premium)*

| Commande | Action |
| --- | --- |
| **Tools → Import Skin from Enigma2** | Copie un dossier de skin du récepteur vers le dossier `skins` d'OSD |
| **Tools → Export Skin to Enigma2** | Copie le skin ouvert vers le récepteur |

### Ce qui est envoyé

Avant la copie, l'export vérifie le skin ouvert :

- avec des **modifications non enregistrées**, il demande *Save now and then export?* – **Oui** enregistre et envoie, **Non** envoie la version déjà sur le disque ;
- avec des modifications non appliquées dans l'**éditeur de code**, il s'arrête : appliquez-les d'abord.

Si le dossier du skin existe déjà sur le récepteur, une fenêtre indique combien de fichiers sont nouveaux ou modifiés, avec leur liste, et vous laisse choisir :

- **Envoyer seulement les fichiers modifiés** (par défaut, rapide) : un fichier compte comme modifié s'il manque sur le récepteur, a une autre taille ou est plus récent sur le PC. Les fichiers remplacés sont d'abord copiés dans `<skin>_backup_<date>`.
- **Envoyer tout le skin** : le dossier du récepteur est d'abord sauvegardé, puis tout est copié.

Si Samba refuse de renommer le dossier pour la sauvegarde, OSD le sauvegarde par copie et écrase les fichiers sur place.

## Recharger le skin sur le récepteur

Après l'export, OSD demande **Reload the skin on the box now?** (aussi dans **Tools → Reload Skin on the Box**). Le skin se recharge **sans redémarrer Enigma2**.

Le rechargement doit s'exécuter dans Enigma2 : il utilise donc un petit plugin compagnon, **OSD Skin Reload** :

1. La première fois, le récepteur ne répond pas : OSD propose d'**installer le plugin par FTP** et de redémarrer l'interface. Répondez **Oui** ; ce n'est nécessaire qu'une fois.
2. Ensuite, OSD écrit un fichier signal sur le partage réseau ; le plugin le voit en 2 secondes, recharge le skin et répond. OSD affiche *Skin reloaded on the box*.

| Image | Résultat |
| --- | --- |
| openATV, OpenPLi, teamBlue | le skin se recharge sur place |
| OpenViX, OpenBH (pas de rechargement) | le plugin redémarre l'interface |

Dans le journal Telnet du récepteur, le plugin écrit des lignes commençant par `[OSDSkinReload]`. Les fichiers du plugin sont dans le dossier `BoxPlugin` d'OSD ; sur le récepteur, ils vont dans `/usr/lib/enigma2/python/Plugins/Extensions/OSDSkinReload`.


## Telnet *(premium)*

**Tools → Telnet Commands** (ou le bouton Telnet) ouvre un terminal vers le récepteur.

1. Appuyez sur **Connect**.
2. Double-cliquez sur une commande de la liste pour l'exécuter ou la modifier, ou tapez la vôtre.
3. **Add Command** enregistre vos propres commandes.

Commandes prêtes :

| Commande | Exécute |
| --- | --- |
| Enigma2 Restart | `init 4 && killall -9 enigma2 && init 3` |
| Systemctl Restart | `systemctl stop enigma2 && systemctl start enigma2` |
| Take Screenshot | `grab /tmp/screenshot.png` |
| Show Log | `tail -20 /var/log/messages` |
| Show Processes | `top -b -n 1 \| head -20` |
| Free Memory | `free -h` |
| Network Info | `ifconfig` |
| Reboot Box / Shutdown | `reboot` / `halt` |

## Composants du skin depuis le récepteur

**Check Skin Against Image → Skin components... → Download from the box** copie par FTP les renderers et converters du récepteur ([chapitre 10](10-check-skin.md)).

## Skin Information *(premium)*

**Tools → Skin Information** affiche une analyse du skin ouvert : nom, auteur, version, résolution, nombre de screens, panels, includes, couleurs, polices et attributs, avec un diagnostic. **Export** l'enregistre dans un fichier.
