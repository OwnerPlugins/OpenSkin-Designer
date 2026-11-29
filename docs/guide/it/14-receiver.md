# 14. Lavorare con il decoder

Alcuni strumenti parlano con il decoder in rete. Impostali una volta sola.

## Impostazioni di rete

1. **File → Open**, poi **Configure** (nella parte di rete della finestra).
2. Compila:
    - **Network path**: la cartella delle skin del decoder come percorso di rete Windows (UNC), per esempio `\\192.168.1.78\root\usr\share\enigma2`;
    - **Telnet**: host, porta (23), utente, password;
    - **FTP**: host, porta (21), utente, password.

Su quasi tutti i decoder l'utente è `root`. La condivisione di rete deve essere attiva sul decoder (Samba).

## Aprire le skin dal decoder *(premium)*

Con un percorso di rete impostato, le skin del decoder compaiono nell'elenco di **File → Open** accanto a quelle locali.

## Import ed export *(premium)*

| Comando | Cosa fa |
| --- | --- |
| **Tools → Import Skin from Enigma2** | Copia una cartella skin dal decoder nella cartella `skins` di OSD |
| **Tools → Export Skin to Enigma2** | Copia la skin aperta sul decoder |

Dopo un export, riavvia l'interfaccia del decoder per vedere la modifica (vedi Telnet sotto).

## Telnet *(premium)*

**Tools → Telnet Commands** (o il pulsante Telnet) apre un terminale verso il decoder.

1. Premi **Connect**.
2. Doppio clic su un comando dell'elenco per eseguirlo o modificarlo, oppure scrivine uno tuo.
3. **Add Command** salva i tuoi comandi.

Comandi già pronti:

| Comando | Esegue |
| --- | --- |
| Enigma2 Restart | `init 4 && killall -9 enigma2 && init 3` |
| Systemctl Restart | `systemctl stop enigma2 && systemctl start enigma2` |
| Take Screenshot | `grab /tmp/screenshot.png` |
| Show Log | `tail -20 /var/log/messages` |
| Show Processes | `top -b -n 1 \| head -20` |
| Free Memory | `free -h` |
| Network Info | `ifconfig` |
| Reboot Box / Shutdown | `reboot` / `halt` |

## Componenti della skin dal decoder

**Check Skin Against Image → Skin components... → Download from the box** copia via FTP i renderer e i converter del decoder ([capitolo 10](10-check-skin.md)).

## Skin Information *(premium)*

**Tools → Skin Information** mostra un'analisi della skin aperta: nome, autore, versione, risoluzione, numero di screen, panel, include, colori, font e attributi, con una diagnostica. **Export** la salva in un file.
