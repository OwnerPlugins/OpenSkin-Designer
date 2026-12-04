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

### Cosa viene inviato

Prima di copiare, l'export controlla la skin aperta:

- con **modifiche non salvate** chiede *Salvare adesso e poi esportare?* – **Sì** salva e invia, **No** invia la versione già sul disco;
- con modifiche nell'**editor del codice** non ancora applicate si ferma: applicale prima.

Se la cartella della skin esiste già sul decoder, una finestra mostra quanti file sono nuovi o modificati, con l'elenco, e ti fa scegliere:

- **Invia solo i file modificati** (predefinito, veloce): un file conta come modificato se manca sul decoder, ha un'altra dimensione o è più recente sul PC. I file che sostituisce vengono prima copiati in `<skin>_backup_<data>`.
- **Invia tutta la skin**: prima si fa il backup della cartella sul decoder, poi si copia tutto.

Se Samba non permette di rinominare la cartella per il backup, OSD fa il backup copiandola e sovrascrive i file al loro posto.

## Ricaricare la skin sul decoder

Dopo l'export OSD chiede **Ricaricare adesso la skin sul box?** (anche da **Tools → Ricarica la skin sul box**). La skin si ricarica **senza riavviare Enigma2**.

La ricarica deve girare dentro Enigma2, per questo usa un piccolo plugin compagno, **OSD Skin Reload**:

1. La prima volta il decoder non risponde: OSD propone di **installare il plugin via FTP** e riavviare la GUI. Rispondi **Sì**; serve una sola volta.
2. Da quel momento OSD scrive un file segnale sulla condivisione di rete; il plugin lo vede entro 2 secondi, ricarica la skin e risponde. OSD mostra *Skin ricaricata sul box*.

| Immagine | Risultato |
| --- | --- |
| openATV, OpenPLi, teamBlue | la skin si ricarica al volo |
| OpenViX, OpenBH (senza ricarica della skin) | il plugin riavvia la GUI |

Nel log Telnet del decoder il plugin scrive righe che iniziano con `[OSDSkinReload]`. I file del plugin sono nella cartella `BoxPlugin` di OSD; sul decoder vanno in `/usr/lib/enigma2/python/Plugins/Extensions/OSDSkinReload`.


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
