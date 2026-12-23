# Neo11 Silver

A white and silver icon theme for KDE Plasma 6, matching the start menu [Neo11Menu](https://github.com/RembrandtZ4/Neo11Menu) – plus cursors, a Plasma style, a color scheme and a window decoration for the complete Neo11 look.

- Own icons in a consistent silver style for installed apps, folders, drives and the most common file types
- The glyphs fill about 90 % of the area and leave some room – so they look as delicate in the taskbar as on Windows 11
- All other icons (buttons, system sections, rare file types …) come from Breeze Dark automatically – the install script makes sure KDE doesn't replace them with silver icons by mistake
- Branded apps (browser, Steam, mail …) deliberately get their own neutral icons instead of their logos

![Overview](docs/uebersicht.png)

![Taskbar](docs/taskleiste.png)

## Install

```bash
git clone https://github.com/RembrandtZ4/Neo11-Icons.git
cd Neo11-Icons
./install.sh
```

Then: **System Settings ▸ Colors & Themes ▸ Icons ▸ “Neo11 Silber”**.

## Colored folders and file types

By default, apps stay silver (calm taskbar), but **folders are yellow like on Windows 11** and **file types are colored sheets with a white emblem** – PDF red, video purple, music orange, images teal and so on. That makes files easy to tell apart, even at 16 px in the details list.

![Colored folders and file types](docs/farbe.png)

**Music and video files** look like the file icons of the [NeoNote Media Player](https://github.com/RembrandtZ4/NeoNote-Media-Player): a light sheet with a blue neon note or film strip and the format label (MP3, FLAC, MKV …). In the small list view (up to 31 px) without the label.

![Music and video in NeoNote style](docs/neonote-medien.png)

All of this is optional – in **Neo Settings ▸ Personalization ▸ Neo11 icons** or on the command line:

```bash
./install.sh --silber            # everything silver (original style)
./install.sh --farbe             # colored folders and file types (default)
./install.sh --blatt-farbig      # file types: colored sheet (default) – or --blatt-gross / --blatt-klein
./install.sh --medien-neonote    # music/video in NeoNote style (default) – or --medien-normal
```

The choice is remembered (`~/.config/neo11-icons.conf`) and can be combined with the size, e.g. `./install.sh --silber 75`.

## Change the icon size

```bash
./install.sh 75     # glyphs fill 75 % of the area (default: 90)
```

The chosen size is remembered – a later `./install.sh` without a number keeps it.

## Add new icons

All glyphs and mappings are in `tools/generate.py` (`GLYPHS` plus `APPS`, `PLACES_EXTRA`, `DEVICES`, `MIMETYPES`). After a change:

```bash
python3 tools/generate.py
./install.sh
```

## Cursors “Neo11 Zeiger”

Matching cursors in the same style: white, slightly silver shapes with a soft shadow, 22 cursors (incl. an animated busy circle) in sizes from 24 to 96 px.

![Cursors](docs/zeiger.png)

```bash
./install-zeiger.sh
```

Then: **System Settings ▸ Colors & Themes ▸ Cursors ▸ “Neo11 Zeiger”**. The cursors are generated with `python3 zeiger/tools/generate_cursors.py` (needs `rsvg-convert`).

## Plasma style and color scheme “Neo11”

Dark Plasma style based on Fluent-round-dark with a **silver accent** instead of blue and readable tooltips (origin: `plasma/HERKUNFT.md`).

```bash
./install-plasma.sh --aktivieren
```

Without `--aktivieren` it is only installed; then pick “Neo11” under **Colors & Themes ▸ Plasma Style** and **▸ Colors**.

## Window decoration “Neo11”

Opaque title bar with round buttons based on Fluent-round-dark – the close button lights up **silver** instead of red on hover, matching the Neo11 accent. Buttons like Windows 11: app icon on the left, minimize, maximize and close on the right. Enabled together with `--aktivieren`, or on its own with:

```bash
./install-plasma.sh --fenster
```

Or: **System Settings ▸ Colors & Themes ▸ Window Decorations ▸ “Neo11”**.

**Faster alternative with Klassy:** Aurorae decorations (Fluent, Neo11) can make the mouse stutter briefly whenever a new window opens, especially with NVIDIA on Wayland. `./install-plasma.sh --klassy` installs [Klassy](https://github.com/paulmcauley/klassy) (a C++ decoration, as fast as Breeze) with a Neo11 preset: Windows 11 buttons, silver close button, rounded corners.

![Window decoration Neo11 – active window in front, mouse over the close button; inactive window behind](docs/fensterdekoration.png)

![Window buttons: normal, hover, pressed](docs/fensterknoepfe.png)

## Taskbar like Windows 11

```
./install-plasma.sh --taskleiste-win11
```

Sets the panel to 48 px – the buttons are then 40 × 40 px. Plasma restarts briefly. For freely adjustable icon size and spacing, use the [Neo11 Taskbar](https://github.com/RembrandtZ4/Neo11-Taskbar).

## Flat icons “Neo11” for Neo Explorer

A second, independent icon set: flat, almost square light yellow folders, special folders (Home, Downloads, Documents, Pictures, Music, Videos, Desktop …) fully colored with a white emblem, file types as fine sheets with a colored label band (TXT, PDF, DOCX, ZIP, PY …), drives and devices with subtle depth, and fine square-line buttons. Two variants: **Neo11** for light and **Neo11-Dark** for dark surfaces. [Neo Explorer](https://github.com/RembrandtZ4/Neo-Explorer) picks them automatically; they can also be used system-wide. Missing icons come from Breeze.

![Neo11](docs/neo11.png)

```bash
./install-neo11.sh        # also done by ./install.sh
```

The icons are generated by `tools/generate_neo11.py` (labels are converted to paths, so no font is needed).

## Remove

```bash
rm -rf ~/.local/share/icons/Neo11-Silber ~/.local/share/icons/Neo11 ~/.local/share/icons/Neo11-Dark ~/.local/share/icons/Neo11-Zeiger ~/.icons/Neo11-Zeiger
rm -rf ~/.local/share/plasma/desktoptheme/Neo11 ~/.local/share/color-schemes/Neo11.colors
rm -rf ~/.local/share/aurorae/themes/Neo11
```

---

# Neo11 Silber (Deutsch)

Weiß-silbernes Icon-Theme für KDE Plasma 6, passend zum Startmenü [Neo11Menu](https://github.com/RembrandtZ4/Neo11Menu).

- Eigene Symbole im einheitlichen Silberstil für die installierten Programme, für Ordner, Laufwerke und die häufigsten Dateitypen
- Die Motive füllen etwa 90 % der Fläche und lassen etwas Luft – so wirken sie in der Taskleiste so zierlich wie unter Windows 11
- Alle übrigen Symbole (Schaltflächen, Systemabschnitt, seltene Dateitypen …) kommen automatisch von Breeze Dark – das Installskript sorgt dafür, dass KDE sie nicht versehentlich durch Silber-Symbole ersetzt
- Markenprogramme (Browser, Steam, Mail …) bekommen bewusst eigene, neutrale Symbole statt ihrer Logos

![Übersicht](docs/uebersicht.png)

![Taskleiste](docs/taskleiste.png)

## Installation

```bash
git clone https://github.com/RembrandtZ4/Neo11-Icons.git
cd Neo11-Icons
./install.sh
```

Danach: **Systemeinstellungen ▸ Farben & Design ▸ Symbole ▸ „Neo11 Silber“**.

## Farbige Ordner und Dateitypen

Standardmäßig bleiben die Programme silbern (ruhige Taskleiste), aber **Ordner sind gelb wie bei Windows 11** und **Dateitypen sind farbige Blätter mit weißem Motiv** – PDF rot, Video lila, Musik orange, Bilder türkis usw. So lassen sich Dateien auch in der kleinen Listenansicht (16 px) gut auseinanderhalten.

![Farbige Ordner und Dateitypen](docs/farbe.png)

**Musik- und Videodateien** sehen aus wie die Dateisymbole des [NeoNote Media Players](https://github.com/RembrandtZ4/NeoNote-Media-Player): helles Blatt mit blauer Neon-Note bzw. Filmstreifen und dem Formatkürzel (MP3, FLAC, MKV …). In der kleinen Listenansicht (bis 31 px) ohne Kürzel.

![Musik und Video im NeoNote-Stil](docs/neonote-medien.png)

Alles ist optional – in **Neo Settings ▸ Personalisierung ▸ Neo11-Symbole** oder im Terminal:

```bash
./install.sh --silber            # alles silbern (ursprünglicher Stil)
./install.sh --farbe             # farbige Ordner und Dateitypen (Standard)
./install.sh --blatt-farbig      # Dateitypen als farbiges Blatt (Standard) – oder --blatt-gross / --blatt-klein
./install.sh --medien-neonote    # Musik/Video im NeoNote-Stil (Standard) – oder --medien-normal
```

Die Wahl wird gemerkt (`~/.config/neo11-icons.conf`) und lässt sich mit der Größe kombinieren, z. B. `./install.sh --silber 75`.

## Symbolgröße ändern

```bash
./install.sh 75     # Motive füllen 75 % der Fläche (Standard: 90)
```

Die gewählte Größe wird gemerkt – ein späteres `./install.sh` ohne Zahl behält sie bei. Die endgültige Größe in der Taskleiste hängt außerdem von der Leistenhöhe ab.

## Neue Symbole hinzufügen

Alle Motive und Zuordnungen stehen in `tools/generate.py` (`GLYPHS` sowie `APPS`, `PLACES_EXTRA`, `DEVICES`, `MIMETYPES`). Nach einer Änderung:

```bash
python3 tools/generate.py
./install.sh
```

## Mauszeiger „Neo11 Zeiger“

Passende Mauszeiger im gleichen Stil: weiße, leicht silberne Formen mit weichem Schatten, 22 Zeiger (inkl. animiertem Warten-Kreis) in den Größen 24 bis 96 px.

![Zeiger](docs/zeiger.png)

```bash
./install-zeiger.sh
```

Danach: **Systemeinstellungen ▸ Farben & Design ▸ Mauszeiger ▸ „Neo11 Zeiger“**.
Die Zeiger werden mit `python3 zeiger/tools/generate_cursors.py` aus den Motiven im Skript erzeugt (benötigt `rsvg-convert`).

## Plasma-Stil und Farbschema „Neo11“

Dunkler Plasma-Stil auf Basis von Fluent-round-dark mit **silbernem Akzent** statt Blau und lesbaren Infofenstern (Herkunft siehe `plasma/HERKUNFT.md`).

```bash
./install-plasma.sh --aktivieren
```

Ohne `--aktivieren` wird nur installiert; dann in den Systemeinstellungen unter **Farben & Design ▸ Plasma-Stil** und **▸ Farben** jeweils „Neo11“ wählen.

## Fensterdekoration „Neo11“

Undurchsichtige Titelleiste mit runden Knöpfen auf Basis von Fluent-round-dark – der Schließen-Knopf leuchtet beim Drüberfahren **silbern** statt rot, passend zum Neo11-Akzent. Wird bei `--aktivieren` mit eingeschaltet, einzeln mit:

```bash
./install-plasma.sh --fenster
```

Oder: **Systemeinstellungen ▸ Farben & Design ▸ Fensterdekorationen ▸ „Neo11“**.

**Schnellere Alternative mit Klassy:** Aurorae-Dekorationen (Fluent, Neo11) können beim Öffnen jedes neuen Fensters die Maus kurz stocken lassen, besonders mit NVIDIA unter Wayland. `./install-plasma.sh --klassy` installiert [Klassy](https://github.com/paulmcauley/klassy) (Dekoration in C++, so flink wie Breeze) mit einer Neo11-Voreinstellung: Knöpfe wie Windows 11, Schließen-Knopf silbern, runde Ecken.

![Fensterdekoration Neo11 – vorne aktiv, Maus über dem Schließen-Knopf; hinten ein inaktives Fenster](docs/fensterdekoration.png)

![Fensterknöpfe: normal, Drüberfahren, gedrückt](docs/fensterknoepfe.png)

## Taskleiste wie Windows 11

Tipp: Mit der [Neo11 Taskleiste](https://github.com/RembrandtZ4/Neo11-Taskbar) lassen sich Symbolgröße, Knopfgröße und Abstände frei einstellen – unabhängig von der Leistenhöhe.

```
./install-plasma.sh --taskleiste-win11
```

Stellt die Leiste auf 48 px Höhe – die Knöpfe sind dann 40 × 40 px groß. Plasma startet danach kurz neu.

Kleinere Symbole in der Taskleiste: `./install.sh 75` (siehe „Symbolgröße ändern“) – Plasma 6 erlaubt keine eigene Symbolgröße nur für die Taskleiste.

## Flache Symbole „Neo11“ für Neo Explorer

Ein zweiter, eigenständiger Symbolsatz: flache, fast eckige hellgelbe Ordner, besondere Ordner (Start, Downloads, Dokumente, Bilder, Musik, Videos, Desktop …) ganz eingefärbt mit weißem Motiv, Dateitypen als feines Blatt mit farbigem Band und Kürzel (TXT, PDF, DOCX, ZIP, PY …), Laufwerke und Geräte mit feiner Tiefe und feine eckige Bedienelemente. Zwei Fassungen: **Neo11** für helle und **Neo11-Dark** für dunkle Oberflächen. [Neo Explorer](https://github.com/RembrandtZ4/Neo-Explorer) nimmt sie automatisch, sie lassen sich aber auch systemweit wählen. Fehlende Symbole kommen von Breeze.

![Neo11](docs/neo11.png)

```bash
./install-neo11.sh        # macht ./install.sh gleich mit
```

Erzeugt werden die Symbole mit `tools/generate_neo11.py` (die Kürzel sind in Pfade umgewandelt, es wird keine Schrift gebraucht).

## Entfernen

```bash
rm -rf ~/.local/share/icons/Neo11-Silber ~/.local/share/icons/Neo11 ~/.local/share/icons/Neo11-Dark ~/.local/share/icons/Neo11-Zeiger ~/.icons/Neo11-Zeiger
rm -rf ~/.local/share/plasma/desktoptheme/Neo11 ~/.local/share/color-schemes/Neo11.colors
rm -rf ~/.local/share/aurorae/themes/Neo11
```
