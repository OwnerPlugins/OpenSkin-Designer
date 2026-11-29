# 12. Color Profiles *(Premium)*

Mit Color Profiles legen Sie die Farben des ganzen Skins an einer Stelle fest und wechseln zwischen Versionen (Dunkel, Hell, Blau...), ohne die Screens anzufassen.

## Drei Ideen

| | Was es ist | Beispiel |
| --- | --- | --- |
| **Palette** | Benannte Farben | `grey950 = #10151b23`, `blue500 = #001e88e5` |
| **Rollen** | Wofür eine Farbe da ist | Screen-Hintergrund, Text, gewählte Zeile, rote Taste... |
| **Profile** | Welche Farbe jede Rolle bekommt | Dark: Background = grey950; Light: Background = grey100 |

Die Screens nutzen die **Rollennamen** (`foregroundColor="Foreground"`), also ändert ein Profilwechsel den ganzen Skin.

## Öffnen und bearbeiten

1. Öffnen Sie den Skin, dann **Tools → Color Profiles...**.
2. Wählen Sie oben das Profil (Dark und Light zum Start) oder **New**, **Copy**, **Rename**, **Delete**.
3. **Palette** (links): **Add**, **Edit** (oder Doppelklick), **Remove**. **From the skin** übernimmt alle Farben aus `<colors>` des Skins.
4. **Roles** (rechts): Wählen Sie eine Rolle und ihre Farbe:
    - **From the palette**: eine Farbe der Palette;
    - **By hand**: `#aarrggbb` eintippen oder **Pick...** drücken, und die Transparenz einstellen (0 = deckend).
5. **Save** speichert die Profile in `osd_colors.json` neben `skin.xml`.

## Rollen

| Gruppe | Rollen (Farbname im Skin) |
| --- | --- |
| Screen | Background, Foreground, ForegroundSecondary, TitleForeground, TitleBackground |
| Listen | ListBackground, ListForeground, ListSelectedBackground, ListSelectedForeground, ListMarkedBackground, ListMarkedForeground |
| Linien | Border, ScrollbarForeground, ScrollbarBackground |
| Tasten | key_red, key_green, key_yellow, key_blue, key_text, key_back |
| Status | StatusOk, StatusWarning, StatusError |

## Apply to skin

**Apply to skin** schreibt das gewählte Profil:

- ein `<color name="<Rolle>" value="..."/>` pro Rolle in `<colors>`;
- die Window-Style-Farben, verbunden mit den Rollen, mit den Namen des gewählten Images (neue Namen bei openATV, alte bei den anderen; bei openATV werden alte Namen entfernt, die kollidieren würden).

Bevor Farben überschrieben werden, die mit anderem Wert schon existieren, listet OSD sie auf und fragt. Rückgängig nimmt die ganze Aktion in einem Schritt zurück. Speichern Sie den Skin, um sie zu behalten.

## Rollen in einem bestehenden Skin nutzen

Ein bestehender Skin (zum Beispiel Aglare) nutzt in den Screens eigene Namen (`black1`, `white1`, `#101010`), also ändert ein Profil allein dort nichts. **Use roles in screens...** stellt ihn um:

1. Das Fenster listet jede Farbe, die die Screens nutzen, wie oft, und das Attribut, in dem sie am häufigsten vorkommt.
2. OSD schlägt für die wahrscheinlichsten eine Rolle vor (das häufigste `backgroundColor` → Background, `foregroundColorSelected` → Selected row text...). Ändern Sie sie: Wählen Sie eine oder mehrere Farben und die Rolle darunter. **(leave as is)** lässt eine Farbe, wie sie ist.
3. Ein gelber Hinweis warnt, wenn zwei verschiedene Farben dieselbe Rolle bekommen (sie werden gleich aussehen).
4. **Replace in the screens**:
    - das Profil übernimmt die aktuellen Werte für die gewählten Rollen, der Skin sieht also gleich aus;
    - die Rollenfarben werden geschrieben;
    - die Screens bekommen die Rollennamen.

Ab dann färbt eine geänderte Rollenfarbe plus **Apply to skin** jeden Screen um, der sie nutzte. Farbverläufe und Farblisten (`foregroundColors="a,b"`) bleiben unverändert. Rückgängig nimmt alles in einem Schritt zurück.

Tipp: Probieren Sie es zuerst an einer Kopie des Skins.
