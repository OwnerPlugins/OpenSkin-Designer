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

### Was gesendet wird

Vor dem Kopieren prüft der Export den offenen Skin:

- bei **ungespeicherten Änderungen** fragt er *Save now and then export?* – **Ja** speichert und sendet, **Nein** sendet die Version auf der Festplatte;
- bei nicht übernommenen Änderungen im **Code-Editor** bricht er ab: übernehmen Sie sie zuerst.

Wenn der Skin-Ordner auf dem Receiver schon existiert, zeigt ein Fenster, wie viele Dateien neu oder geändert sind, mit ihrer Liste, und lässt Sie wählen:

- **Nur geänderte Dateien senden** (Standard, schnell): Eine Datei gilt als geändert, wenn sie auf dem Receiver fehlt, eine andere Größe hat oder auf dem PC neuer ist. Die ersetzten Dateien werden vorher nach `<skin>_backup_<Datum>` kopiert.
- **Den ganzen Skin senden**: Der Ordner auf dem Receiver wird zuerst gesichert, dann wird alles kopiert.

Wenn Samba das Umbenennen des Ordners für die Sicherung verweigert, sichert OSD ihn per Kopie und überschreibt die Dateien an Ort und Stelle.

## Den Skin auf dem Receiver neu laden

Nach dem Export fragt OSD **Reload the skin on the box now?** (auch unter **Tools → Reload Skin on the Box**). Der Skin wird **ohne Neustart von Enigma2** neu geladen.

Das Neuladen muss innerhalb von Enigma2 laufen, deshalb nutzt es ein kleines Begleit-Plugin, **OSD Skin Reload**:

1. Beim ersten Mal antwortet der Receiver nicht: OSD bietet an, **das Plugin per FTP zu installieren** und die Oberfläche neu zu starten. Antworten Sie **Ja**; das ist nur einmal nötig.
2. Danach schreibt OSD eine Signaldatei auf die Netzwerkfreigabe; das Plugin sieht sie innerhalb von 2 Sekunden, lädt den Skin neu und antwortet. OSD zeigt *Skin reloaded on the box*.

| Image | Ergebnis |
| --- | --- |
| openATV, OpenPLi, teamBlue | der Skin wird direkt neu geladen |
| OpenViX, OpenBH (kein Skin-Neuladen) | das Plugin startet die Oberfläche neu |

Im Telnet-Log des Receivers schreibt das Plugin Zeilen, die mit `[OSDSkinReload]` beginnen. Die Plugin-Dateien liegen im Ordner `BoxPlugin` von OSD; auf dem Receiver kommen sie nach `/usr/lib/enigma2/python/Plugins/Extensions/OSDSkinReload`.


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
