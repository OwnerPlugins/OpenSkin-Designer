# 13. Color Buttons *(Premium)*

Die roten, grünen, gelben und blauen Tasten erscheinen in den meisten Screens. **Tools → Color Buttons...** legt ihr Aussehen einmal fest und schreibt es in die Screens.

## Warum OSD aufpassen muss

Der Code jedes Screens erzeugt die Tasten auf verschiedene Weise:

| Im Code erzeugt als | Muss im Skin geschrieben werden als |
| --- | --- |
| StaticText | `<widget source="key_red" render="Label" .../>` |
| Label oder Button | `<widget name="key_red" .../>` |

Die falsche Form stoppt den Screen. OSD liest die richtige Form für jeden Screen aus dem Image-Katalog und schreibt nur die Tasten, die der Code dieses Screens erzeugt.

## Schritte

1. Wählen Sie das Image in Image Catalog.
2. Wählen Sie einen Screen im Baum (oder keinen, um an allen Screens zu arbeiten).
3. **Tools → Color Buttons...**.
4. Wählen Sie den **Stil**:
    - **Filled**: der Text auf der Farbe;
    - **Color bar under the text**: ein Farbbalken unter dem Text;
    - **Icon + text**: die Symboldatei nutzt `{color}`, zum Beispiel wird `buttons/{color}.png` zu `buttons/red.png`;
    - **Colored text only**: nur farbiger Text.
5. Stellen Sie **Breite**, **Höhe**, **Abstand**, **linken** und **unteren Rand**, **Balkenhöhe**, **Symbolgröße** und **Schrift** (`Regular;24`) ein. Die Vorschau nutzt die Farben des Skins.
6. Wählen Sie **wo**: den gewählten Screen oder alle Screens, deren Code Farbtasten hat.
7. Lassen Sie **Remove the key_red ... key_blue widgets already in those screens** angehakt, sonst sind die Tasten doppelt.
8. Drücken Sie **Write the buttons**.

**Save style** speichert den Stil in `osd_buttons.json`.

## Gut zu wissen

- Die erzeugten Elemente stehen zwischen zwei Kommentaren, `<!-- osd:buttons begin -->` und `<!-- osd:buttons end -->`. Erneutes Schreiben ersetzt nur sie.
- Die Farben sind Rollennamen (`key_red`, `key_text`, `key_back`): Ein Farbprofil färbt auch die Tasten um.
- Screens, die für ihre Tasten ein `<panel>` nutzen (Aglare tut das), hätten doppelte Tasten: OSD sagt, wie viele Screens Panels nutzen, prüfen Sie sie.
- Rückgängig nimmt die ganze Aktion in einem Schritt zurück.
