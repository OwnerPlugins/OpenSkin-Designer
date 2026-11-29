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

Après un export, redémarrez l'interface du récepteur pour voir la modification (voir Telnet ci-dessous).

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
