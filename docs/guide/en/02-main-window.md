# 2. The main window

The window has four parts.

| Part | Where | What it does |
| --- | --- | --- |
| **Skin tree** | left | Every element of the skin: screens, panels, includes, colors, fonts, widgets |
| **Designer** | centre, *Designer* tab | The selected screen drawn as on the receiver; move and resize with the mouse |
| **Code** | centre, *Code* tab | The XML of the selected element, with highlighting and folding |
| **Properties** | left, under the tree | The attributes of the selected element (position, size, colors, font...) |

## Toolbars

The main toolbar, from left to right:

| Button | Action |
| --- | --- |
| Exit | Close OSD |
| New / Open / Save | Create, open and save a skin |
| Add Label / Add Pixmap / Add Widget | Add an element to the selected screen |
| Delete Element | Delete the selected element |
| Undo / Redo | Take back or repeat the last change |
| Hide Root | Hide or show the tree panel, to give the designer more room |
| Edit Root | Show the whole file in the Code tab, with the screens folded |
| Add Include | Add an `<include>` to the skin |
| Add Screen / Add Panel | Create a new screen or panel |
| Move Up / Move Down | Move the selected screen one place |
| Sort Screens | Sort the screens alphabetically (see **Sort** menu) |
| Telnet | Open the Telnet window *(premium)* |

The designer toolbar (above the designer) is explained in [chapter 5](05-designer.md).

## Menus

| Menu | Contents |
| --- | --- |
| **File** | New, Open, Open skin from folder, Open other XML from same folder, Open Screen, Import Screen, Save, Save As |
| **Edit** | Undo, Redo, delete |
| **Element** | Add screen, panel, label, pixmap, widget, include; Add OpenATV Element; Create New Include File |
| **Template** | Insert ready-made XML from the `templates` folder |
| **Settings** | Preferences, Colors, Fonts, Resolution, WindowStyles, options |
| **Sort** | Case sensitive, Case insensitive, Restore original |
| **Tools** | Convert Skin, Telnet Commands, Import/Export Skin, Skin Information, Image Catalog, Check Skin Against Image, Screen Coverage, Color Profiles, Color Buttons, License |
| **Units** | Pixels, Millimeters, Centimeters, Inches (for the rulers and properties) |
| **?** | Information (About), Check for updates, Keyboard Shortcuts, User guide |

## Status bar

The bar at the bottom shows the grid size (*Grid: Off* or the step in pixels) and short messages about the last action.
