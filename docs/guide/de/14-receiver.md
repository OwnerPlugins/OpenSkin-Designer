# 14. Mit dem Receiver arbeiten

Einige Werkzeuge sprechen über das Netzwerk mit dem Receiver. Richten Sie sie einmal ein.

## Netzwerkeinstellungen

1. **File → Open**, dann **Configure** (im Netzwerkteil des Fensters).
2. Füllen Sie aus:
    - **Network path**: den Skin-Ordner des Receivers als Windows-Netzwerkpfad (UNC), zum Beispiel `\\192.168.1.78\root\usr\share\enigma2`;
    - **Telnet**: Host, Port (23), Benutzer, Passwort;
    - **FTP**: Host, Port (21), Benutzer, Passwort.

Auf den meisten Receivern ist der Benutzer `root`. Die Netzwerkfreigabe muss auf dem Receiver aktiv sein (Samba).

## Skins vom Receiver öffnen *(Premium)*

Mit gesetztem Netzwerkpfad erscheinen die Skins des Receivers in der Liste von **File → Open** neben den lokalen.

## Import und Export *(Premium)*

| Befehl | Was er tut |
| --- | --- |
| **Tools → Import Skin from Enigma2** | Kopiert einen Skin-Ordner vom Receiver in den Ordner `skins` von OSD |
| **Tools → Export Skin to Enigma2** | Kopiert den offenen Skin auf den Receiver |

Starten Sie nach einem Export die Oberfläche des Receivers neu, um die Änderung zu sehen (siehe Telnet unten).

## Telnet *(Premium)*

**Tools → Telnet Commands** (oder die Telnet-Schaltfläche) öffnet ein Terminal zum Receiver.

1. Drücken Sie **Connect**.
2. Doppelklicken Sie auf einen Befehl der Liste, um ihn auszuführen oder zu bearbeiten, oder tippen Sie einen eigenen.
3. **Add Command** speichert Ihre eigenen Befehle.

Fertige Befehle:

| Befehl | Führt aus |
| --- | --- |
| Enigma2 Restart | `init 4 && killall -9 enigma2 && init 3` |
| Systemctl Restart | `systemctl stop enigma2 && systemctl start enigma2` |
| Take Screenshot | `grab /tmp/screenshot.png` |
| Show Log | `tail -20 /var/log/messages` |
| Show Processes | `top -b -n 1 \| head -20` |
| Free Memory | `free -h` |
| Network Info | `ifconfig` |
| Reboot Box / Shutdown | `reboot` / `halt` |

## Skin-Komponenten vom Receiver

**Check Skin Against Image → Skin components... → Download from the box** kopiert die Renderer und Converter des Receivers per FTP ([Kapitel 10](10-check-skin.md)).

## Skin Information *(Premium)*

**Tools → Skin Information** zeigt eine Analyse des offenen Skins: Name, Autor, Version, Auflösung, Anzahl der Screens, Panels, Includes, Farben, Schriften und Attribute, mit Diagnose. **Export** speichert sie als Datei.
