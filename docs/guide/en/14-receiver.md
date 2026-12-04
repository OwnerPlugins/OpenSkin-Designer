# 14. Working with the receiver

Some tools talk to the receiver over the network. Set them up once.

## Network settings

1. **File → Open**, then **Configure** (in the network part of the window).
2. Fill in:
    - **Network path**: the skins folder of the receiver as a Windows network path (UNC), for example `\\192.168.1.78\root\usr\share\enigma2`;
    - **Telnet**: host, port (23), user, password;
    - **FTP**: host, port (21), user, password.

On most receivers the user is `root`. The network share must be enabled on the receiver (Samba).

## Open skins from the receiver *(premium)*

With a network path set, the skins on the receiver appear in the **File → Open** list next to the local ones.

## Import and export *(premium)*

| Command | What it does |
| --- | --- |
| **Tools → Import Skin from Enigma2** | Copies a skin folder from the receiver to the `skins` folder of OSD |
| **Tools → Export Skin to Enigma2** | Copies the open skin to the receiver |

### What is sent

Before copying, the export checks the open skin:

- with **unsaved changes** it asks *Save now and then export?* – **Yes** saves and sends, **No** sends the version already on disk;
- with changes in the **code editor** not applied yet it stops: apply them first.

If the skin folder already exists on the receiver, a window shows how many files are new or changed, with their list, and lets you choose:

- **Send only the changed files** (default, fast): a file counts as changed when it is missing on the receiver, has another size or is newer on the PC. The files it replaces are copied first into `<skin>_backup_<date>`.
- **Send the whole skin**: the folder on the receiver is backed up first, then everything is copied.

If Samba refuses to rename the folder for the backup, OSD backs it up by copy and overwrites the files in place.

## Reload the skin on the receiver

After the export OSD asks **Reload the skin on the box now?** (also in **Tools → Reload Skin on the Box**). The skin reloads **without restarting Enigma2**.

The reload must run inside Enigma2, so it uses a small companion plugin, **OSD Skin Reload**:

1. The first time the receiver does not answer: OSD offers to **install the plugin by FTP** and restart the GUI. Answer **Yes**; this is needed only once.
2. From then on OSD writes a signal file on the network share; the plugin sees it within 2 seconds, reloads the skin and answers. OSD shows *Skin reloaded on the box*.

| Image | Result |
| --- | --- |
| openATV, OpenPLi, teamBlue | the skin reloads in place |
| OpenViX, OpenBH (no skin reload) | the plugin restarts the GUI |

In the Telnet log of the receiver the plugin writes lines starting with `[OSDSkinReload]`. The plugin files are in the `BoxPlugin` folder of OSD; on the receiver they go to `/usr/lib/enigma2/python/Plugins/Extensions/OSDSkinReload`.


## Telnet *(premium)*

**Tools → Telnet Commands** (or the Telnet button) opens a terminal to the receiver.

1. Press **Connect**.
2. Double-click a command of the list to run or edit it, or type your own.
3. **Add Command** saves your own commands.

Ready-made commands:

| Command | Runs |
| --- | --- |
| Enigma2 Restart | `init 4 && killall -9 enigma2 && init 3` |
| Systemctl Restart | `systemctl stop enigma2 && systemctl start enigma2` |
| Take Screenshot | `grab /tmp/screenshot.png` |
| Show Log | `tail -20 /var/log/messages` |
| Show Processes | `top -b -n 1 \| head -20` |
| Free Memory | `free -h` |
| Network Info | `ifconfig` |
| Reboot Box / Shutdown | `reboot` / `halt` |

## Skin components from the receiver

**Check Skin Against Image → Skin components... → Download from the box** copies the receiver's renderers and converters with FTP ([chapter 10](10-check-skin.md)).

## Skin Information *(premium)*

**Tools → Skin Information** shows an analysis of the open skin: name, author, version, resolution, number of screens, panels, includes, colors, fonts and attributes, with diagnostics. **Export** saves it as a file.
