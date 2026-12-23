#!/usr/bin/env python3
"""Erzeugt die Symbolpakete „Neo11“ (helle Oberfläche) und „Neo11-Dark“ (dunkle Oberfläche).

Stil: flach, fast eckig, keine Verläufe/Schatten. Ordner hellgelb mit schmalem Band unter der Lasche,
Motive blau. Dateitypen = weißes Blatt mit Knick, farbigem Band mit Kürzel und Inhaltsandeutung.
Bedienelemente = feine eckige Striche, Farbe über die KDE-Farbklasse „ColorScheme-Text“ (KDE färbt sie
selbst passend um; ohne KDE gilt die eingetragene Farbe).

Aufruf:  python3 tools/generate_neo11.py            → schreibt Neo11/ und Neo11-Dark/ ins Repo
Die Kürzel auf den Bändern werden mit fontTools aus Inter Bold in Pfade umgewandelt – die fertigen
SVG-Dateien brauchen also keine Schrift. Zum Erzeugen wird Inter nur auf dem Rechner des Entwicklers gebraucht.
"""
import math, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------------------------------------ Farben
Y, YB = "#ffd966", "#f6c443"          # Ordner, Band
BLUE = "#3d8bfd"
GRAPH, GRAPH2 = "#3a3f48", "#6c747f"   # Laufwerke
METAL = "#c9cfd7"
LED = "#5ee38a"
PAGE, EDGE, FOLD = "#ffffff", "#c9d0d9", "#d3d9e1"
INK = {"light": "#2b2f36", "dark": "#e8ebef"}

# ------------------------------------------------------------------------------------------------ Text → Pfad
_FONT = None


def _font():
    global _FONT
    if _FONT is None:
        from fontTools.ttLib import TTFont
        for p in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf", "/usr/share/fonts/OTF/Inter-Bold.otf",
                  "/usr/share/fonts/inter/Inter-Bold.otf"):
            if os.path.exists(p):
                _FONT = TTFont(p)
                break
        else:
            sys.exit("Inter Bold nicht gefunden (nur zum Erzeugen nötig)")
    return _FONT


def text_path(txt, cx, baseline, size, fill="#fff", track=0.04):
    from fontTools.pens.svgPathPen import SVGPathPen
    f = _font()
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    hm = f["hmtx"]
    names = [cmap.get(ord(c), ".notdef") for c in txt]
    adv = [hm[n][0] for n in names]
    width = sum(adv) + track * upm * (len(txt) - 1)
    s = size / upm
    x = -width / 2
    out = []
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        gs[n].draw(pen)
        d = pen.getCommands()
        if d:
            out.append(f'<path transform="translate({cx + x * s:.2f} {baseline}) scale({s:.5f} {-s:.5f})" d="{d}"/>')
        x += a + track * upm
    return f'<g fill="{fill}">{"".join(out)}</g>'


# ------------------------------------------------------------------------------------------------ Grundformen
def svg64(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">{body}</svg>\n'


def motif(p, cy=39, w=3, col=BLUE):
    return (f'<g transform="translate(32 {cy})" fill="none" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="butt" stroke-linejoin="miter">{p}</g>')


def fill_motif(p, cy=39, col=BLUE):
    return f'<g transform="translate(32 {cy})" fill="{col}">{p}</g>'


FOLDER = f'<path d="M6 12 H26 L31 18 H58 V53 H6 Z" fill="{Y}"/><rect x="6" y="22" width="52" height="3" fill="{YB}"/>'


def folder(m=""):
    return svg64(FOLDER + m)


def folder_open(m=""):
    return svg64(f'<path d="M6 12 H26 L31 18 H58 V26 H6 Z" fill="{YB}"/>'
                 f'<path d="M6 53 L11 26 H63 L58 53 Z" fill="{Y}"/>' + m)


# Ordner-Motive (um 0,0; ca. ±9)
M_HOME = '<path d="M-9 0 L0 -8 L9 0 M-6.5 -2 V8 H6.5 V-2"/>'
M_DL = '<path d="M0 -8 V4 M-5.5 -1 L0 4.5 L5.5 -1 M-8 9 H8"/>'
M_PIC = '<rect x="-9" y="-7" width="18" height="14"/><path d="M-9 6 L-3 0 L2 5 L4.5 2.5 L9 6"/>'
M_PIC_F = '<rect x="2" y="-4" width="3" height="3"/>'
M_MUS = '<path d="M-3 6 V-8 H7 V4"/>'
M_MUS_F = '<rect x="-8.5" y="3" width="5.5" height="5.5"/><rect x="1.5" y="1" width="5.5" height="5.5"/>'
M_VID = '<rect x="-9" y="-7" width="18" height="14"/>'
M_VID_F = '<path d="M-2.5 -3.5 L3.5 0 L-2.5 3.5 Z"/>'
M_DOC = '<path d="M-7 -8 H3 L7 -4 V8 H-7 Z M-3.5 -1.5 H3.5 M-3.5 3 H3.5"/>'
M_DESK = '<rect x="-9" y="-7" width="18" height="12"/><path d="M0 5 V9 M-5 9 H5"/>'
M_TPL = '<path d="M-7 -8 H7 V8 H-7 Z" stroke-dasharray="3 2.4"/>'
M_RECENT = '<circle cx="0" cy="0" r="8"/><path d="M0 -4.5 V0 L3.5 2.5"/>'
M_NET = '<rect x="-3" y="-9" width="6" height="5"/><rect x="-10" y="4" width="6" height="5"/><rect x="4" y="4" width="6" height="5"/><path d="M0 -4 V0 M-7 4 V0 H7 V4"/>'
M_CLOUD = '<path d="M-8 6 H7 A4.5 4.5 0 0 0 6 -3 A6 6 0 0 0 -5 -3 A4.5 4.5 0 0 0 -8 6 Z"/>'
M_GIT = '<circle cx="-4" cy="-6" r="2.2"/><circle cx="-4" cy="6" r="2.2"/><circle cx="5" cy="-1" r="2.2"/><path d="M-4 -3.8 V3.8 M-4 2 Q-4 -1 3 -1"/>'
M_PUB = '<circle cx="-4" cy="-3" r="3"/><circle cx="5" cy="-3" r="2.5"/><path d="M-10 8 V6 A4 4 0 0 1 -6 2 H-2 A4 4 0 0 1 2 6 V8 M4.5 2 H6 A3.5 3.5 0 0 1 9.5 5.5 V8"/>'
M_GAMES = '<rect x="-9" y="-5" width="18" height="11"/><path d="M-5 -1 V3 M-7 1 H-3"/>'
M_GAMES_F = '<rect x="3" y="-1" width="2.5" height="2.5"/><rect x="5.5" y="1.8" width="2.5" height="2.5"/>'


def fm(stroke, fill=None, cy=39, w=3):
    return motif(stroke, cy, w) + (fill_motif(fill, cy) if fill else "")


PLACES = {
    "folder": folder(),
    "inode-directory": folder(),
    "folder-open": folder_open(),
    "folder-drag-accept": folder_open(),
    "user-home": folder(fm(M_HOME)),
    "folder-home": folder(fm(M_HOME)),
    "go-home-folder": folder(fm(M_HOME)),
    "folder-download": folder(fm(M_DL)),
    "folder-downloads": folder(fm(M_DL)),
    "folder-pictures": folder(fm(M_PIC, M_PIC_F, w=2.6)),
    "folder-images": folder(fm(M_PIC, M_PIC_F, w=2.6)),
    "folder-music": folder(fm(M_MUS, M_MUS_F, w=2.6)),
    "folder-sound": folder(fm(M_MUS, M_MUS_F, w=2.6)),
    "folder-videos": folder(fm(M_VID, M_VID_F, w=2.6)),
    "folder-video": folder(fm(M_VID, M_VID_F, w=2.6)),
    "folder-documents": folder(fm(M_DOC, w=2.6)),
    "folder-text": folder(fm(M_DOC, w=2.6)),
    "user-desktop": folder(fm(M_DESK, w=2.6)),
    "folder-desktop": folder(fm(M_DESK, w=2.6)),
    "folder-templates": folder(fm(M_TPL, w=2.6)),
    "folder-recent": folder(fm(M_RECENT, w=2.6)),
    "folder-network": folder(fm(M_NET, w=2.4)),
    "folder-remote": folder(fm(M_NET, w=2.4)),
    "folder-cloud": folder(fm(M_CLOUD, w=2.6)),
    "folder-git": folder(fm(M_GIT, w=2.4)),
    "folder-publicshare": folder(fm(M_PUB, w=2.4)),
    "folder-public": folder(fm(M_PUB, w=2.4)),
    "folder-games": folder(fm(M_GAMES, M_GAMES_F, w=2.6)),
    "folder-development": folder(fm('<path d="M-4 -6 L-10 0 L-4 6 M4 -6 L10 0 L4 6"/>', w=2.6)),
}


def trash(full):
    body = (f'<rect x="12" y="12" width="40" height="6" fill="{GRAPH2}"/><rect x="26" y="7" width="12" height="5" fill="{GRAPH2}"/>'
            f'<path d="M15 20 H49 L46 58 H18 Z" fill="{METAL}"/>'
            f'<g fill="{GRAPH2}" opacity=".55"><rect x="22" y="26" width="3" height="25"/><rect x="30.5" y="26" width="3" height="25"/>'
            f'<rect x="39" y="26" width="3" height="25"/></g>')
    if full:
        body = (f'<path d="M18 19 L24 3 L36 7 L32 19 Z" fill="#fff" stroke="{EDGE}" stroke-width="1.5"/>'
                f'<path d="M30 19 L44 6 L52 15 L44 19 Z" fill="{Y}"/>'
                f'<path d="M15 20 H49 L46 58 H18 Z" fill="{METAL}"/>'
                f'<g fill="{GRAPH2}" opacity=".55"><rect x="22" y="26" width="3" height="25"/><rect x="30.5" y="26" width="3" height="25"/>'
                f'<rect x="39" y="26" width="3" height="25"/></g>')
    return svg64(body)


PLACES["user-trash"] = trash(False)
PLACES["user-trash-full"] = trash(True)
PLACES["document-open-recent"] = svg64(f'<circle cx="32" cy="32" r="26" fill="{BLUE}"/>'
                                       '<path d="M32 16 V32 L43 39" fill="none" stroke="#fff" stroke-width="4.5"/>')
PLACES["network-workgroup"] = svg64(f'<circle cx="32" cy="32" r="26" fill="{BLUE}"/>'
                                    '<g fill="none" stroke="#fff" stroke-width="3"><ellipse cx="32" cy="32" rx="11" ry="26"/>'
                                    '<path d="M6 32 H58 M10 19 H54 M10 45 H54 M32 6 V58"/></g>')
PLACES["start-here"] = svg64("".join(f'<rect x="{8 + c * 17}" y="{8 + r * 17}" width="14" height="14" fill="{BLUE}"/>' for r in range(3) for c in range(3)))
PLACES["bookmarks"] = svg64(f'<path d="M16 6 H48 V58 L32 46 L16 58 Z" fill="{BLUE}"/>')
PLACES["favorites"] = PLACES["bookmarks"]
PLACES["folder-favorites"] = folder(fill_motif('<path d="M0 -9 L2.6 -3 L9 -2.6 L4 1.6 L5.6 8 L0 4.5 L-5.6 8 L-4 1.6 L-9 -2.6 L-2.6 -3 Z"/>'))

# ------------------------------------------------------------------------------------------------ Geräte


def ssd(root=False):
    b = (f'<rect x="4" y="16" width="56" height="32" fill="{GRAPH}"/><rect x="10" y="22" width="28" height="20" fill="{FOLD}"/>'
         '<rect x="14" y="27" width="15" height="2.6" fill="#8a929d"/><rect x="14" y="33" width="20" height="2.6" fill="#8a929d"/>'
         f'<rect x="43" y="39" width="12" height="3" fill="{BLUE}"/><rect x="49" y="22" width="5" height="5" fill="{LED}"/>')
    if root:   # Systemlaufwerk: Etikett mit „/“ (Wurzelverzeichnis) statt Strichen
        b = (f'<rect x="4" y="16" width="56" height="32" fill="{GRAPH}"/><rect x="10" y="22" width="28" height="20" fill="{BLUE}"/>'
             '<path d="M28 25 L20 39" stroke="#fff" stroke-width="3.5" stroke-linecap="butt"/>'
             f'<rect x="43" y="39" width="12" height="3" fill="{BLUE}"/><rect x="49" y="22" width="5" height="5" fill="{LED}"/>')
    return svg64(b)


def hdd():
    return svg64(f'<rect x="4" y="16" width="56" height="32" fill="#8b939e"/><rect x="4" y="38" width="56" height="10" fill="{GRAPH2}"/>'
                 f'<rect x="10" y="42" width="14" height="2.6" fill="{METAL}"/><rect x="50" y="41" width="5" height="5" fill="{LED}"/>')


def usb():
    return svg64('<g transform="rotate(-35 32 32)">'
                 f'<rect x="24" y="3" width="16" height="15" fill="{METAL}"/>'
                 '<rect x="28" y="7" width="3" height="3" fill="#6b737e"/><rect x="33" y="7" width="3" height="3" fill="#6b737e"/>'
                 f'<rect x="19" y="17" width="26" height="44" fill="{GRAPH}"/><rect x="19" y="17" width="26" height="5" fill="{BLUE}"/></g>')


def sdcard():
    return svg64(f'<path d="M16 4 H40 L50 14 V60 H16 Z" fill="{GRAPH}"/>'
                 + "".join(f'<rect x="{20 + i * 6}" y="8" width="3.5" height="9" fill="#e3b341"/>' for i in range(4))
                 + f'<rect x="20" y="28" width="26" height="18" fill="{BLUE}"/>')


def optical():
    return svg64(f'<circle cx="32" cy="32" r="27" fill="{METAL}"/><circle cx="32" cy="32" r="27" fill="none" stroke="#aab3be" stroke-width="2"/>'
                 f'<path d="M32 5 A27 27 0 0 1 59 32 H44 A12 12 0 0 0 32 20 Z" fill="#e6eaef"/>'
                 f'<circle cx="32" cy="32" r="9" fill="{GRAPH2}"/><circle cx="32" cy="32" r="4" fill="#fff"/>')


def removable():
    return svg64(f'<rect x="8" y="14" width="48" height="36" fill="{GRAPH}"/><rect x="8" y="14" width="48" height="5" fill="{BLUE}"/>'
                 f'<rect x="16" y="28" width="32" height="3" fill="{GRAPH2}"/><rect x="46" y="41" width="5" height="5" fill="{LED}"/>')


def monitor():
    return svg64(f'<rect x="4" y="8" width="56" height="36" fill="{GRAPH}"/><rect x="8" y="12" width="48" height="28" fill="#5aa0ff"/>'
                 f'<rect x="28" y="44" width="8" height="8" fill="{GRAPH2}"/><rect x="16" y="52" width="32" height="4" fill="{GRAPH2}"/>')


def laptop():
    return svg64(f'<rect x="10" y="12" width="44" height="30" fill="{GRAPH}"/><rect x="13" y="15" width="38" height="24" fill="#5aa0ff"/>'
                 f'<path d="M4 44 H60 V50 H4 Z" fill="{GRAPH2}"/>')


def phone():
    return svg64(f'<rect x="18" y="4" width="28" height="56" fill="{GRAPH}"/><rect x="21" y="10" width="22" height="42" fill="#5aa0ff"/>'
                 f'<rect x="28" y="55" width="8" height="2.5" fill="{GRAPH2}"/>')


def server():
    rows = ""
    for i, y in enumerate((8, 26, 44)):
        rows += (f'<rect x="8" y="{y}" width="48" height="14" fill="{GRAPH}"/>'
                 f'<rect x="14" y="{y + 5.5}" width="18" height="3" fill="{GRAPH2}"/>'
                 f'<rect x="46" y="{y + 4.5}" width="5" height="5" fill="{LED if i == 0 else BLUE}"/>')
    return svg64(rows)


def network_wired():
    return svg64(f'<rect x="20" y="6" width="24" height="18" fill="{GRAPH}"/><rect x="6" y="40" width="18" height="18" fill="{GRAPH}"/>'
                 f'<rect x="40" y="40" width="18" height="18" fill="{GRAPH}"/>'
                 f'<path d="M32 24 V32 M15 40 V32 H49 V40" fill="none" stroke="{BLUE}" stroke-width="3.5"/>')


DEVICES = {
    "drive-harddisk": hdd(),
    "drive-harddisk-solidstate": ssd(),
    "drive-harddisk-root": ssd(True),
    "drive-harddisk-system": ssd(True),
    "drive-removable-media": removable(),
    "drive-removable-media-usb": usb(),
    "drive-removable-media-usb-pendrive": usb(),
    "media-removable": usb(),
    "media-flash": sdcard(),
    "media-flash-sd-mmc": sdcard(),
    "media-flash-memory-stick": sdcard(),
    "drive-optical": optical(),
    "media-optical": optical(),
    "media-optical-cd": optical(),
    "media-optical-dvd": optical(),
    "media-optical-data": optical(),
    "computer": monitor(),
    "video-display": monitor(),
    "computer-laptop": laptop(),
    "phone": phone(),
    "smartphone": phone(),
    "network-server": server(),
    "network-server-database": server(),
    "network-wired": network_wired(),
}

# ------------------------------------------------------------------------------------------------ Dateitypen
G_LINES = lambda c: (f'<g fill="{c}" opacity=".45"><rect x="18" y="14" width="20" height="1.8"/><rect x="18" y="19" width="26" height="1.8"/>'
                     f'<rect x="18" y="24" width="17" height="1.8"/><rect x="18" y="29" width="23" height="1.8"/><rect x="18" y="34" width="14" height="1.8"/></g>')
G_CODE = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.9" opacity=".75"><path d="M24 15 L18.5 21 L24 27 M36 15 L41.5 21 L36 27 M32 13 L28 29"/></g>')
G_TERM = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.9" opacity=".75"><path d="M18 14 L25 20 L18 26 M28 30 H40"/></g>')
G_ZIP = lambda c: (f'<g fill="{c}" opacity=".7">' + "".join(
    f'<rect x="{29.5 if i % 2 else 32}" y="{8 + i * 3.6}" width="2.5" height="2.5"/>' for i in range(8)) + '</g>')
G_TABLE = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.5" opacity=".75"><rect x="18" y="13" width="26" height="21"/>'
                     '<path d="M18 20 H44 M18 27 H44 M27 13 V34"/></g>')
G_SLIDE = lambda c: (f'<g fill="{c}" opacity=".75"><rect x="18" y="24" width="6" height="10"/><rect x="27" y="16" width="6" height="18"/>'
                     '<rect x="36" y="20" width="6" height="14"/></g>')
G_IMAGE = lambda c: (f'<g fill="{c}" opacity=".75"><path d="M17 34 L26 22 L33 30 L37 25 L45 34 Z"/><rect x="36" y="13" width="5" height="5"/></g>')
G_NOTE = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.9" opacity=".8"><path d="M27 31 V13 H40 V28"/></g>'
                    f'<g fill="{c}" opacity=".8"><rect x="21" y="28" width="6.5" height="6.5"/><rect x="34" y="25" width="6.5" height="6.5"/></g>')
G_PLAY = lambda c: f'<path d="M25 13 L40 23 L25 33 Z" fill="{c}" opacity=".8"/>'
G_DISC = lambda c: (f'<circle cx="31" cy="23" r="11" fill="none" stroke="{c}" stroke-width="1.9" opacity=".75"/>'
                    f'<circle cx="31" cy="23" r="3" fill="{c}" opacity=".75"/>')
G_GEAR = lambda c: _gear(31, 23, 11, 8.2, c)
G_BOX = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.8" opacity=".75"><path d="M19 17 L31 11 L43 17 V31 L31 37 L19 31 Z M19 17 L31 23 L43 17 M31 23 V37"/></g>')
G_DB = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.8" opacity=".75"><ellipse cx="31" cy="14" rx="11" ry="4"/>'
                  '<path d="M20 14 V32 A11 4 0 0 0 42 32 V14 M20 23 A11 4 0 0 0 42 23"/></g>')
G_CAL = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.8" opacity=".75"><rect x="19" y="14" width="24" height="20"/><path d="M19 20 H43 M25 10 V16 M37 10 V16"/></g>')
G_PERSON = lambda c: (f'<g fill="{c}" opacity=".75"><circle cx="31" cy="18" r="5.5"/><path d="M20 35 V31 A6 6 0 0 1 26 25 H36 A6 6 0 0 1 42 31 V35 Z"/></g>')
G_BOOK = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.8" opacity=".75"><path d="M18 14 H28 A3 3 0 0 1 31 17 V35 A3 3 0 0 0 28 32 H18 Z M44 14 H34 A3 3 0 0 0 31 17 V35 A3 3 0 0 1 34 32 H44 Z"/></g>')
G_ARROW = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="2" opacity=".75"><path d="M31 11 V30 M24 23 L31 30 L38 23 M21 35 H41"/></g>')
G_QUEST = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="2" opacity=".6"><path d="M25 17 A6 6 0 1 1 33 23 Q31 24 31 27 V29"/></g>'
                     f'<rect x="29.5" y="32" width="3" height="3" fill="{c}" opacity=".6"/>')
G_LOCK = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.9" opacity=".75"><path d="M25 22 V17 A6 6 0 0 1 37 17 V22"/></g>'
                    f'<rect x="21" y="22" width="20" height="13" fill="{c}" opacity=".75"/>')
G_WEB = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.7" opacity=".75"><circle cx="31" cy="23" r="11"/>'
                   '<ellipse cx="31" cy="23" rx="4.5" ry="11"/><path d="M20 23 H42"/></g>')
G_FONT = lambda c: '<g opacity=".75">' + text_path("Aa", 31, 33, 19, c, 0.0) + '</g>'
G_LINK = lambda c: (f'<g fill="none" stroke="{c}" stroke-width="1.9" opacity=".75"><path d="M26 28 L36 18 M28 15 L32 11 H38 L42 15 V21 L38 25 M34 31 L30 35 H24 L20 31 V25 L24 21"/></g>')


def _gear(cx, cy, ro, ri, c, teeth=8):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4) - math.pi / 2
        r = ro if (i % 4) in (1, 2) else ri
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return (f'<g opacity=".75"><polygon points="{" ".join(pts)}" fill="{c}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{ri * 0.42:.2f}" fill="{PAGE}"/></g>')


C = {"text": "#6b7686", "code": "#2f9e6b", "web": "#e8772e", "pdf": "#e5484d", "zip": "#7c6bd6", "doc": "#2b6cdf",
     "sheet": "#1f9d55", "slide": "#e8662e", "image": "#13a3a3", "audio": "#e0559a", "video": "#8b5cf6",
     "disk": "#5b6b80", "exe": "#3a3f48", "font": "#c2410c", "pkg": "#b7791f", "db": "#0f766e", "cal": "#e5484d",
     "vcard": "#2b6cdf", "book": "#a16207", "torrent": "#22a05a", "unknown": "#9aa3ae", "key": "#d97706", "link": "#3d8bfd"}

# Name → (Kürzel, Farbe, Inhaltsandeutung)
MIME = {
    # Text & Code
    "text-plain": ("TXT", "text", G_LINES), "text-x-generic": ("TXT", "text", G_LINES),
    "text-x-readme": ("TXT", "text", G_LINES), "text-x-log": ("LOG", "text", G_LINES),
    "text-markdown": ("MD", "text", G_LINES), "text-x-markdown": ("MD", "text", G_LINES),
    "application-rtf": ("RTF", "text", G_LINES), "text-rtf": ("RTF", "text", G_LINES),
    "text-x-python": ("PY", "code", G_CODE), "text-x-python3": ("PY", "code", G_CODE),
    "application-x-shellscript": ("SH", "code", G_TERM), "text-x-script": ("SH", "code", G_TERM),
    "application-x-executable-script": ("SH", "code", G_TERM),
    "text-x-csrc": ("C", "code", G_CODE), "text-x-c": ("C", "code", G_CODE), "text-x-chdr": ("H", "code", G_CODE),
    "text-x-c++src": ("CPP", "code", G_CODE), "text-x-c++hdr": ("HPP", "code", G_CODE),
    "text-x-java": ("JAVA", "code", G_CODE), "text-x-rust": ("RS", "code", G_CODE), "text-rust": ("RS", "code", G_CODE),
    "text-x-go": ("GO", "code", G_CODE), "text-x-qml": ("QML", "code", G_CODE), "text-x-makefile": ("MAKE", "code", G_CODE),
    "text-x-cmake": ("CMAKE", "code", G_CODE), "text-x-patch": ("DIFF", "code", G_CODE), "text-x-diff": ("DIFF", "code", G_CODE),
    "text-x-source": ("CODE", "code", G_CODE), "text-x-lua": ("LUA", "code", G_CODE),
    "application-x-php": ("PHP", "code", G_CODE), "application-x-perl": ("PL", "code", G_CODE),
    "application-x-ruby": ("RB", "code", G_CODE), "text-x-csharp": ("CS", "code", G_CODE),
    "application-json": ("JSON", "code", G_CODE), "application-xml": ("XML", "code", G_CODE), "text-xml": ("XML", "code", G_CODE),
    "application-x-yaml": ("YAML", "code", G_CODE), "application-yaml": ("YAML", "code", G_CODE), "text-x-yaml": ("YAML", "code", G_CODE),
    "application-toml": ("TOML", "code", G_CODE), "text-x-toml": ("TOML", "code", G_CODE),
    "application-sql": ("SQL", "code", G_CODE), "text-x-sql": ("SQL", "code", G_CODE),
    "text-x-ini": ("INI", "code", G_CODE), "text-x-config": ("CONF", "code", G_CODE),
    # Web
    "text-html": ("HTML", "web", G_WEB), "application-xhtml+xml": ("HTML", "web", G_WEB),
    "text-css": ("CSS", "web", G_CODE), "application-javascript": ("JS", "web", G_CODE),
    "text-javascript": ("JS", "web", G_CODE), "application-x-javascript": ("JS", "web", G_CODE),
    "application-typescript": ("TS", "web", G_CODE), "text-x-typescript": ("TS", "web", G_CODE),
    "application-x-mswinurl": ("URL", "link", G_LINK), "text-uri-list": ("URL", "link", G_LINK),
    # PDF & Office
    "application-pdf": ("PDF", "pdf", G_LINES), "application-postscript": ("PS", "pdf", G_LINES),
    "application-epub+zip": ("EPUB", "book", G_BOOK), "application-x-mobipocket-ebook": ("MOBI", "book", G_BOOK),
    "x-office-document": ("DOC", "doc", G_LINES), "application-msword": ("DOC", "doc", G_LINES),
    "application-vnd.openxmlformats-officedocument.wordprocessingml.document": ("DOCX", "doc", G_LINES),
    "application-vnd.oasis.opendocument.text": ("ODT", "doc", G_LINES),
    "x-office-spreadsheet": ("XLS", "sheet", G_TABLE), "application-vnd.ms-excel": ("XLS", "sheet", G_TABLE),
    "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet": ("XLSX", "sheet", G_TABLE),
    "application-vnd.oasis.opendocument.spreadsheet": ("ODS", "sheet", G_TABLE), "text-csv": ("CSV", "sheet", G_TABLE),
    "x-office-presentation": ("PPT", "slide", G_SLIDE), "application-vnd.ms-powerpoint": ("PPT", "slide", G_SLIDE),
    "application-vnd.openxmlformats-officedocument.presentationml.presentation": ("PPTX", "slide", G_SLIDE),
    "application-vnd.oasis.opendocument.presentation": ("ODP", "slide", G_SLIDE),
    "x-office-calendar": ("ICS", "cal", G_CAL), "text-calendar": ("ICS", "cal", G_CAL),
    "x-office-address-book": ("VCF", "vcard", G_PERSON), "text-vcard": ("VCF", "vcard", G_PERSON), "text-x-vcard": ("VCF", "vcard", G_PERSON),
    # Archive
    "application-zip": ("ZIP", "zip", G_ZIP), "application-x-zip": ("ZIP", "zip", G_ZIP),
    "application-x-7z-compressed": ("7Z", "zip", G_ZIP), "application-x-rar": ("RAR", "zip", G_ZIP),
    "application-vnd.rar": ("RAR", "zip", G_ZIP), "application-x-tar": ("TAR", "zip", G_ZIP),
    "application-x-compressed-tar": ("TGZ", "zip", G_ZIP), "application-x-bzip-compressed-tar": ("TBZ", "zip", G_ZIP),
    "application-x-xz-compressed-tar": ("TXZ", "zip", G_ZIP), "application-x-zstd-compressed-tar": ("TZST", "zip", G_ZIP),
    "application-gzip": ("GZ", "zip", G_ZIP), "application-x-gzip": ("GZ", "zip", G_ZIP), "application-x-xz": ("XZ", "zip", G_ZIP),
    "application-x-bzip": ("BZ2", "zip", G_ZIP), "application-zstd": ("ZST", "zip", G_ZIP), "application-x-zstd": ("ZST", "zip", G_ZIP),
    "application-x-archive": ("AR", "zip", G_ZIP), "application-x-cpio": ("CPIO", "zip", G_ZIP),
    "package-x-generic": ("PKG", "pkg", G_BOX), "application-x-deb": ("DEB", "pkg", G_BOX),
    "application-vnd.debian.binary-package": ("DEB", "pkg", G_BOX), "application-x-rpm": ("RPM", "pkg", G_BOX),
    "application-vnd.flatpak.ref": ("FLAT", "pkg", G_BOX), "application-vnd.flatpak": ("FLAT", "pkg", G_BOX),
    "application-vnd.appimage": ("APP", "exe", G_GEAR), "application-x-appimage": ("APP", "exe", G_GEAR),
    # Abbilder
    "application-x-iso9660-image": ("ISO", "disk", G_DISC), "application-x-cd-image": ("ISO", "disk", G_DISC),
    "application-x-raw-disk-image": ("IMG", "disk", G_DISC), "application-x-qemu-disk": ("QCOW", "disk", G_DISC),
    "application-x-virtualbox-vdi": ("VDI", "disk", G_DISC), "application-x-apple-diskimage": ("DMG", "disk", G_DISC),
    # Programme
    "application-x-executable": ("EXE", "exe", G_GEAR), "application-x-sharedlib": ("SO", "exe", G_GEAR),
    "application-x-object": ("O", "exe", G_GEAR), "application-x-desktop": ("APP", "exe", G_GEAR),
    "application-x-ms-dos-executable": ("EXE", "exe", G_GEAR), "application-x-msdownload": ("EXE", "exe", G_GEAR),
    "application-x-msi": ("MSI", "exe", G_BOX), "application-x-ms-shortcut": ("LNK", "link", G_LINK),
    "application-x-java-archive": ("JAR", "exe", G_GEAR), "application-x-bat": ("BAT", "code", G_TERM),
    # Schrift, Daten, Sonstiges
    "font-x-generic": ("FONT", "font", G_FONT), "application-x-font-ttf": ("TTF", "font", G_FONT),
    "font-ttf": ("TTF", "font", G_FONT), "font-otf": ("OTF", "font", G_FONT), "application-x-font-otf": ("OTF", "font", G_FONT),
    "font-woff": ("WOFF", "font", G_FONT), "font-woff2": ("WOFF", "font", G_FONT),
    "application-vnd.sqlite3": ("DB", "db", G_DB), "application-x-sqlite3": ("DB", "db", G_DB), "application-x-sqlite2": ("DB", "db", G_DB),
    "application-x-bittorrent": ("TOR", "torrent", G_ARROW),
    "application-pgp-encrypted": ("GPG", "key", G_LOCK), "application-pgp-keys": ("KEY", "key", G_LOCK),
    "application-x-pem-key": ("KEY", "key", G_LOCK), "application-x-x509-ca-cert": ("CRT", "key", G_LOCK),
    "application-pkcs12": ("P12", "key", G_LOCK), "document-encrypted": ("LOCK", "key", G_LOCK),
    "application-octet-stream": ("BIN", "unknown", G_QUEST), "unknown": ("?", "unknown", G_QUEST),
    "application-x-zerosize": ("", "unknown", G_QUEST), "inode-symlink": ("LINK", "link", G_LINK),
    # Medien (werden mit Neo11-Silber auf Wunsch durch den NeoNote-Look ersetzt)
    "audio-x-generic": ("AUDIO", "audio", G_NOTE), "audio-mpeg": ("MP3", "audio", G_NOTE), "audio-x-mpeg": ("MP3", "audio", G_NOTE),
    "audio-flac": ("FLAC", "audio", G_NOTE), "audio-x-flac": ("FLAC", "audio", G_NOTE), "audio-x-wav": ("WAV", "audio", G_NOTE),
    "audio-wav": ("WAV", "audio", G_NOTE), "audio-ogg": ("OGG", "audio", G_NOTE), "audio-x-vorbis+ogg": ("OGG", "audio", G_NOTE),
    "audio-x-opus+ogg": ("OPUS", "audio", G_NOTE), "audio-mp4": ("M4A", "audio", G_NOTE), "audio-aac": ("AAC", "audio", G_NOTE),
    "audio-x-ms-wma": ("WMA", "audio", G_NOTE), "audio-x-mpegurl": ("M3U", "audio", G_LINES), "audio-x-scpls": ("PLS", "audio", G_LINES),
    "application-ogg": ("OGG", "audio", G_NOTE),
    "video-x-generic": ("VIDEO", "video", G_PLAY), "video-mp4": ("MP4", "video", G_PLAY), "video-x-matroska": ("MKV", "video", G_PLAY),
    "video-webm": ("WEBM", "video", G_PLAY), "video-x-msvideo": ("AVI", "video", G_PLAY), "video-quicktime": ("MOV", "video", G_PLAY),
    "video-mpeg": ("MPG", "video", G_PLAY), "video-x-ms-wmv": ("WMV", "video", G_PLAY), "video-x-flv": ("FLV", "video", G_PLAY),
    "video-mp2t": ("TS", "video", G_PLAY), "video-ogg": ("OGV", "video", G_PLAY), "video-3gpp": ("3GP", "video", G_PLAY),
    "application-x-matroska": ("MKV", "video", G_PLAY), "application-x-subrip": ("SRT", "text", G_LINES),
    "image-x-generic": ("BILD", "image", G_IMAGE), "image-png": ("PNG", "image", G_IMAGE), "image-jpeg": ("JPG", "image", G_IMAGE),
    "image-gif": ("GIF", "image", G_IMAGE), "image-webp": ("WEBP", "image", G_IMAGE), "image-svg+xml": ("SVG", "image", G_IMAGE),
    "image-svg+xml-compressed": ("SVGZ", "image", G_IMAGE), "image-bmp": ("BMP", "image", G_IMAGE), "image-tiff": ("TIFF", "image", G_IMAGE),
    "image-heif": ("HEIC", "image", G_IMAGE), "image-avif": ("AVIF", "image", G_IMAGE), "image-x-icon": ("ICO", "image", G_IMAGE),
    "image-vnd.microsoft.icon": ("ICO", "image", G_IMAGE), "image-x-xcf": ("XCF", "image", G_IMAGE),
    "image-vnd.adobe.photoshop": ("PSD", "image", G_IMAGE), "image-x-psd": ("PSD", "image", G_IMAGE),
    "image-x-canon-cr2": ("RAW", "image", G_IMAGE), "image-x-nikon-nef": ("RAW", "image", G_IMAGE),
    "image-x-adobe-dng": ("DNG", "image", G_IMAGE), "image-jxl": ("JXL", "image", G_IMAGE), "image-x-krita": ("KRA", "image", G_IMAGE),
}

PAGE_SHAPE = f'<path d="M12.75 6.75 H38.7 L51.25 19.3 V57.25 H12.75 Z" fill="{PAGE}" stroke="{EDGE}" stroke-width="1.5"/>'
FOLD_SHAPE = f'<path d="M39 6 V19 H52 Z" fill="{FOLD}"/>'


def mime_large(label, color, glyph):
    band = ""
    if label:
        size = {1: 10.5, 2: 10.5, 3: 9.5, 4: 7.8}.get(len(label), 6.6)
        band = f'<rect x="12" y="40" width="40" height="13" fill="{color}"/>' + text_path(label, 32, 50 - (9.5 - size) * 0.35, size)
    return svg64(PAGE_SHAPE + FOLD_SHAPE + glyph(color) + band)


def mime_small(color, glyph):
    # 16-px-Fassung: kräftiger Rand, Band ohne Schrift, Andeutung etwas größer
    page = f'<path d="M12 6 H39 L52 19 V58 H12 Z" fill="{PAGE}" stroke="{EDGE}" stroke-width="3"/>'
    fold = f'<path d="M39 6 V19 H52 Z" fill="{FOLD}"/>'
    g = f'<g transform="translate(32 25) scale(1.15) translate(-31 -23)">{glyph(color)}</g>'
    band = f'<rect x="12" y="44" width="40" height="14" fill="{color}"/>'
    return svg64(page + fold + g + band)


# ------------------------------------------------------------------------------------------------ Fassung 2 (24.12.2026)
# Nach dem ersten Test: normale Ordner bleiben flach und hellgelb, besondere Ordner werden ganz eingefärbt (weißes
# Motiv), Dateien und Geräte bekommen eine feine Tiefe (zarte Verläufe, Licht von oben, weicher Schatten).
# Schatten werden ohne SVG-Filter gezeichnet (versetzte, halbdurchsichtige Kopie der Form) – Qt kennt keine Filter.


def svg64d(defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">'
            f'<defs>{defs}</defs>{body}</svg>\n')


def lg(i, a, b, x2=0, y2=1):
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')


def rr(x, y, w, h, r):
    """Pfad eines Rechtecks mit runden Ecken (für Schattenkopien)."""
    if r <= 0:
        return f"M{x} {y} H{x + w} V{y + h} H{x} Z"
    return (f"M{x + r} {y} H{x + w - r} A{r} {r} 0 0 1 {x + w} {y + r} V{y + h - r} A{r} {r} 0 0 1 {x + w - r} {y + h} "
            f"H{x + r} A{r} {r} 0 0 1 {x} {y + h - r} V{y + r} A{r} {r} 0 0 1 {x + r} {y} Z")


def shadow(d, strength=1.0, transform=""):
    t = f' transform="{transform}"' if transform else ""
    return (f'<g{t}><path d="{d}" transform="translate(0 1.6)" fill="#000" opacity="{.06 * strength:.3f}"/>'
            f'<path d="{d}" transform="translate(0 .8)" fill="#000" opacity="{.10 * strength:.3f}"/></g>')


def lighten(hexcol, f):
    h = hexcol.lstrip("#")
    r, g_, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(round(v + (255 - v) * f) for v in (r, g_, b))


def darken(hexcol, f):
    h = hexcol.lstrip("#")
    r, g_, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(round(v * (1 - f)) for v in (r, g_, b))


# ---------- Ordner: besondere Ordner ganz eingefärbt, weißes Motiv
FC = {"blue": ("#4f96ff", "#2f78ea"), "sky": ("#3fa9f5", "#1f8ddc"), "indigo": ("#5b7cfa", "#3f60e0"),
      "teal": ("#22b8b1", "#119a94"), "pink": ("#f2679f", "#d9487f"), "violet": ("#9a7cf6", "#7c5ae6"),
      "slate": ("#64748b", "#4b5a70"), "cyan": ("#14a8c4", "#0c8aa3"), "green": ("#2fb06e", "#1f8f55"),
      "orange": ("#f08a3c", "#d96f22"), "amber": ("#f2a516", "#d88b06")}


def cfolder(key, m):
    body, band = FC[key]
    return svg64(f'<path d="M6 12 H26 L31 18 H58 V53 H6 Z" fill="{body}"/><rect x="6" y="22" width="52" height="3" fill="{band}"/>' + m)


def wm(stroke, fill=None, w=2.6, cy=39):
    return motif(stroke, cy, w, "#ffffff") + (fill_motif(fill, cy, "#ffffff") if fill else "")


M_STAR = '<path d="M0 -9 L2.6 -3 L9 -2.6 L4 1.6 L5.6 8 L0 4.5 L-5.6 8 L-4 1.6 L-9 -2.6 L-2.6 -3 Z"/>'
for names, key, mot in [
        (("user-home", "folder-home", "go-home-folder"), "blue", wm(M_HOME, w=2.8)),
        (("folder-download", "folder-downloads"), "sky", wm(M_DL, w=2.8)),
        (("folder-documents", "folder-text"), "indigo", wm(M_DOC)),
        (("folder-pictures", "folder-images"), "teal", wm(M_PIC, M_PIC_F)),
        (("folder-music", "folder-sound"), "pink", wm(M_MUS, M_MUS_F, 2.7)),
        (("folder-videos", "folder-video"), "violet", wm(M_VID, M_VID_F)),
        (("user-desktop", "folder-desktop"), "slate", wm(M_DESK)),
        (("folder-templates",), "slate", wm(M_TPL)),
        (("folder-recent",), "slate", wm(M_RECENT)),
        (("folder-network", "folder-remote"), "cyan", wm(M_NET, w=2.4)),
        (("folder-cloud",), "sky", wm(M_CLOUD)),
        (("folder-git",), "orange", wm(M_GIT, w=2.4)),
        (("folder-publicshare", "folder-public"), "green", wm(M_PUB, w=2.4)),
        (("folder-games",), "green", wm(M_GAMES, M_GAMES_F)),
        (("folder-development",), "green", wm('<path d="M-4 -6 L-10 0 L-4 6 M4 -6 L10 0 L4 6"/>')),
        (("folder-favorites",), "amber", fill_motif(M_STAR, 39, "#ffffff"))]:
    for n in names:
        PLACES[n] = cfolder(key, mot)

# ---------- Papierkorb, Zuletzt, Netzwerk mit feiner Tiefe


def trash2(full):
    d = lg("tb", "#f4f6f9", "#cdd3db") + lg("tl", "#aeb6c0", "#8d96a2") + lg("pp", "#ffffff", "#e9edf2")
    body_d = "M15 21 H49 L46.5 57 a2 2 0 0 1-2 1.8 H19.5 a2 2 0 0 1-2-1.8 Z"
    out = ""
    if full:
        out += (shadow("M19 20 L25 4 L37 8.5 L32 20 Z", .8) + '<path d="M19 20 L25 4 L37 8.5 L32 20 Z" fill="url(#pp)" stroke="#d3d9e1" stroke-width=".8"/>'
                + '<path d="M30 20 L43 7 L51.5 15.5 L45 20 Z" fill="#ffd966"/>')
    out += (shadow(body_d) + f'<path d="{body_d}" fill="url(#tb)" stroke="#b3bbc5" stroke-width=".8"/>'
            + '<g fill="#8d96a2" opacity=".45"><rect x="22.5" y="27" width="2.4" height="24" rx="1.2"/><rect x="30.8" y="27" width="2.4" height="24" rx="1.2"/>'
              '<rect x="39.1" y="27" width="2.4" height="24" rx="1.2"/></g>'
            + shadow(rr(12, 14, 40, 6, 1.5), .8) + f'<path d="{rr(12, 14, 40, 6, 1.5)}" fill="url(#tl)"/>'
            + f'<path d="{rr(26, 9.5, 12, 5, 1.2)}" fill="url(#tl)"/>')
    return svg64d(d, out)


PLACES["user-trash"] = trash2(False)
PLACES["user-trash-full"] = trash2(True)


def round_badge(inner, c1="#5aa2ff", c2="#2b6fe0"):
    return svg64d(lg("bg", c1, c2), shadow("M32 6 A26 26 0 1 1 31.99 6 Z") + '<circle cx="32" cy="32" r="26" fill="url(#bg)"/>'
                  '<path d="M10 25 A23 23 0 0 1 54 25" fill="none" stroke="#fff" stroke-width="1" opacity=".25"/>' + inner)


PLACES["document-open-recent"] = round_badge('<path d="M32 16 V32 L43 39" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
PLACES["network-workgroup"] = round_badge('<g fill="none" stroke="#fff" stroke-width="2.6"><ellipse cx="32" cy="32" rx="11" ry="25"/>'
                                          '<path d="M7 32 H57 M11 19.5 H53 M11 44.5 H53 M32 7 V57"/></g>', "#2fc0d8", "#0c8aa3")

# ---------- Geräte mit feiner Tiefe
DRV = lg("dt", "#fafbfc", "#e1e5ea") + lg("db", "#c3c9d1", "#a7afb9") + lg("dl", "#454c57", "#2c323a") + lg("ac", "#4f96ff", "#2b6fe0")


def drive2(kind):
    top_d, bot_d = rr(5, 19, 54, 21, 2), "M5 37.5 H59 V43.5 A2 2 0 0 1 57 45.5 H7 A2 2 0 0 1 5 43.5 Z"
    b = (shadow("M5 21 A2 2 0 0 1 7 19 H57 A2 2 0 0 1 59 21 V43.5 A2 2 0 0 1 57 45.5 H7 A2 2 0 0 1 5 43.5 Z")
         + f'<path d="{top_d}" fill="url(#dt)"/><path d="{bot_d}" fill="url(#db)"/>'
         '<rect x="5" y="37.3" width="54" height=".7" fill="#fff" opacity=".6"/>'
         '<rect x="7" y="19.6" width="50" height=".7" fill="#fff"/>'
         '<rect x="50.5" y="40.8" width="5" height="1.6" fill="#3fd174"/>')
    if kind == "ssd":
        b += ('<rect x="10" y="23" width="24" height="10" rx="1" fill="url(#dl)"/>'
              '<rect x="13" y="26.2" width="11" height="1.4" fill="#8d96a3"/><rect x="13" y="29.2" width="16" height="1.4" fill="#8d96a3"/>')
    elif kind == "root":
        b += '<rect x="10" y="23" width="24" height="10" rx="1" fill="url(#ac)"/><path d="M24 24.8 L20 31.2" stroke="#fff" stroke-width="1.9"/>'
    elif kind == "hdd":
        b += '<rect x="10" y="40.8" width="13" height="1.6" fill="#eef1f4"/>'
    elif kind == "removable":
        b += '<rect x="10" y="23" width="24" height="10" rx="1" fill="#f08a3c"/><path d="M22 25 L26.5 29 H17.5 Z M17.5 30.5 H26.5" fill="#fff" stroke="#fff" stroke-width=".8"/>'
    return svg64d(DRV, b)


def usb2():
    d = lg("us", "#f0f3f6", "#c3cad3", 1, 0) + lg("ub", "#4f96ff", "#2b64d4", 1, 0)
    body = rr(21, 17, 22, 42, 3)
    return svg64d(d, shadow(body, 1, "rotate(-35 32 32)") + shadow(rr(25.5, 4, 13, 14, 1), .7, "rotate(-35 32 32)")
                  + '<g transform="rotate(-35 32 32)"><rect x="25.5" y="4" width="13" height="14" rx="1" fill="url(#us)"/>'
                  '<rect x="28.6" y="8" width="2.2" height="2.6" fill="#7d8794"/><rect x="33.2" y="8" width="2.2" height="2.6" fill="#7d8794"/>'
                  f'<path d="{body}" fill="url(#ub)"/><rect x="23" y="19" width="2.2" height="38" rx="1.1" fill="#fff" opacity=".16"/></g>')


def monitor2():
    d = lg("bz", "#434a55", "#272c33") + lg("sc", "#62a8ff", "#2d6fdc", 1, 1) + lg("st", "#d3d8df", "#a9b1bb")
    return svg64d(d, shadow(rr(5, 9, 54, 35, 2)) + shadow(rr(19, 50.5, 26, 3, 1.5), .7)
                  + f'<path d="{rr(5, 9, 54, 35, 2)}" fill="url(#bz)"/><rect x="7.5" y="11.5" width="49" height="30" fill="url(#sc)"/>'
                  '<path d="M7.5 11.5 H33 L20 41.5 H7.5 Z" fill="#fff" opacity=".1"/>'
                  '<path d="M28 44 H36 L37 51 H27 Z" fill="url(#st)"/><rect x="19" y="50.5" width="26" height="3" rx="1.5" fill="url(#st)"/>')


def laptop2():
    d = lg("bz", "#434a55", "#272c33") + lg("sc", "#62a8ff", "#2d6fdc", 1, 1) + lg("st", "#e3e7ec", "#b4bcc6")
    base = "M3 44 H61 V46.5 A2.5 2.5 0 0 1 58.5 49 H5.5 A2.5 2.5 0 0 1 3 46.5 Z"
    return svg64d(d, shadow(rr(9, 12, 46, 32, 2)) + shadow(base)
                  + f'<path d="{rr(9, 12, 46, 32, 2)}" fill="url(#bz)"/><rect x="11.5" y="14.5" width="41" height="27" fill="url(#sc)"/>'
                  '<path d="M11.5 14.5 H34 L22 41.5 H11.5 Z" fill="#fff" opacity=".1"/>'
                  f'<path d="{base}" fill="url(#st)"/><rect x="26" y="44" width="12" height="1.6" rx=".8" fill="#9aa3ae"/>')


def phone2():
    d = lg("bz", "#434a55", "#272c33") + lg("sc", "#62a8ff", "#2d6fdc", 1, 1)
    return svg64d(d, shadow(rr(18, 4, 28, 56, 4)) + f'<path d="{rr(18, 4, 28, 56, 4)}" fill="url(#bz)"/>'
                  '<rect x="20.5" y="9" width="23" height="44" rx="1" fill="url(#sc)"/>'
                  '<path d="M20.5 9 H38 L25 53 H20.5 Z" fill="#fff" opacity=".1"/><rect x="28" y="55.5" width="8" height="2" rx="1" fill="#6b737e"/>')


def server2():
    out = ""
    for i, y in enumerate((7, 25, 43)):
        out += (shadow(rr(8, y, 48, 15, 2)) + f'<path d="{rr(8, y, 48, 15, 2)}" fill="url(#dt)"/>'
                f'<rect x="10" y="{y + .6}" width="44" height=".7" fill="#fff"/>'
                f'<rect x="13" y="{y + 6}" width="18" height="2.4" rx="1.2" fill="#aab3be"/>'
                f'<rect x="46" y="{y + 6}" width="5" height="2.4" rx="1.2" fill="{"#3fd174" if i == 0 else "#4f96ff"}"/>')
    return svg64d(DRV, out)


def optical2():
    d = ('<radialGradient id="dg" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/>'
         '<stop offset=".55" stop-color="#dfe4ea"/><stop offset="1" stop-color="#b4bcc6"/></radialGradient>'
         + lg("sh1", "#bfe3ff", "#f5d0ff", 1, 1))
    return svg64d(d, shadow("M32 5 A27 27 0 1 1 31.99 5 Z") + '<circle cx="32" cy="32" r="27" fill="url(#dg)" stroke="#aab3be" stroke-width=".8"/>'
                  '<path d="M32 5 A27 27 0 0 1 59 32 H45 A13 13 0 0 0 32 19 Z" fill="url(#sh1)" opacity=".55"/>'
                  '<circle cx="32" cy="32" r="9" fill="#c9cfd7" stroke="#9aa3ae" stroke-width=".8"/><circle cx="32" cy="32" r="3.6" fill="#ffffff"/>')


def sdcard2():
    d = lg("bz", "#434a55", "#272c33") + lg("ac", "#4f96ff", "#2b6fe0")
    body = "M18 4 H40 L50 14 V58 A2 2 0 0 1 48 60 H18 A2 2 0 0 1 16 58 V6 A2 2 0 0 1 18 4 Z"
    return svg64d(d, shadow(body) + f'<path d="{body}" fill="url(#bz)"/>'
                  + "".join(f'<rect x="{20.5 + i * 6}" y="8" width="3.4" height="9" rx=".6" fill="#e6b84a"/>' for i in range(4))
                  + '<rect x="20" y="29" width="26" height="18" rx="1.2" fill="url(#ac)"/>')


def wired2():
    d = DRV + lg("bz", "#434a55", "#272c33")
    out = ""
    for x, y in ((20, 6), (6, 40), (40, 40)):
        out += shadow(rr(x, y, 18 if y > 20 else 24, 16, 2)) + f'<path d="{rr(x, y, 18 if y > 20 else 24, 16, 2)}" fill="url(#bz)"/>'
    return svg64d(d, out + '<path d="M32 22 V31 M15 40 V31 H49 V40" fill="none" stroke="#4f96ff" stroke-width="3"/>')


for names, s_ in [(("drive-harddisk",), drive2("hdd")),
                  (("drive-harddisk-solidstate",), drive2("ssd")),
                  (("drive-harddisk-root", "drive-harddisk-system"), drive2("root")),
                  (("drive-removable-media",), drive2("removable")),
                  (("drive-removable-media-usb", "drive-removable-media-usb-pendrive", "media-removable"), usb2()),
                  (("media-flash", "media-flash-sd-mmc", "media-flash-memory-stick"), sdcard2()),
                  (("drive-optical", "media-optical", "media-optical-cd", "media-optical-dvd", "media-optical-data"), optical2()),
                  (("computer", "video-display"), monitor2()), (("computer-laptop",), laptop2()),
                  (("phone", "smartphone"), phone2()), (("network-server", "network-server-database"), server2()),
                  (("network-wired",), wired2())]:
    for n in names:
        DEVICES[n] = s_

# kleine Fassungen (bis 31 px): kräftige Kontur statt zarter Kanten, damit Laufwerke in Listen nicht verblassen


def drive_small(kind):
    b = (f'<path d="{rr(5, 18, 54, 28, 3)}" fill="#e9edf1" stroke="#7d8794" stroke-width="3"/>'
         '<rect x="6.5" y="37" width="51" height="7.5" fill="#b9c1cb"/>'
         '<rect x="47" y="39.3" width="7" height="3" fill="#2fbf68"/>')
    if kind == "ssd":
        b += '<rect x="11" y="23" width="25" height="10" fill="#3a414b"/>'
    elif kind == "root":
        b += '<rect x="11" y="23" width="25" height="10" fill="#2f78ea"/><path d="M26 24.5 L21 31.5" stroke="#fff" stroke-width="2.6"/>'
    elif kind == "removable":
        b += '<rect x="11" y="23" width="25" height="10" fill="#f08a3c"/>'
    return svg64(b)


DEVICES_SMALL = {"drive-harddisk": drive_small("hdd"), "drive-harddisk-solidstate": drive_small("ssd"),
                 "drive-harddisk-root": drive_small("root"), "drive-harddisk-system": drive_small("root"),
                 "drive-removable-media": drive_small("removable")}

# ---------- Dateitypen mit feiner Tiefe
PAGE_D = "M14 5.5 H39 L51.5 18 V57 A1.5 1.5 0 0 1 50 58.5 H14 A1.5 1.5 0 0 1 12.5 57 V7 A1.5 1.5 0 0 1 14 5.5 Z"
DOCD = lg("pg", "#ffffff", "#f1f3f6") + lg("fo", "#eceff3", "#d2d8e0", 1, 1)


def mime_large(label, color, glyph):
    band = ""
    if label:
        size = {1: 9.5, 2: 9, 3: 8.4, 4: 7}.get(len(label), 5.9)
        band = (shadow(rr(9, 41, 36, 12, 1.5), .9) + f'<path d="{rr(9, 41, 36, 12, 1.5)}" fill="url(#bd)"/>'
                + text_path(label, 27, 50 - (8.4 - size) * .4, size, "#fff", 0.06))
    return svg64d(DOCD + lg("bd", lighten(color, .14), darken(color, .08)),
                  shadow(PAGE_D) + f'<path d="{PAGE_D}" fill="url(#pg)" stroke="#d9dee5" stroke-width=".8"/>'
                  '<path d="M39 5.5 V16.5 A1.5 1.5 0 0 0 40.5 18 H51.5 Z" fill="url(#fo)"/>' + glyph(color) + band)


def mime_small(color, glyph):
    page = f'<path d="{PAGE_D}" fill="url(#pg)" stroke="#aeb7c2" stroke-width="2.4"/>'
    g = f'<g transform="translate(32 24) scale(1.15) translate(-31 -23)">{glyph(color)}</g>'
    band = f'<rect x="13.7" y="43" width="36.6" height="14.3" fill="{color}"/>'
    return svg64d(DOCD, page + '<path d="M39 5.5 V16.5 A1.5 1.5 0 0 0 40.5 18 H51.5 Z" fill="#d2d8e0"/>' + g + band)


# ------------------------------------------------------------------------------------------------ Bedienelemente
A = {
    "edit-cut": '<rect x="2.5" y="9.5" width="4" height="4"/><rect x="9.5" y="9.5" width="4" height="4"/><path d="M6.5 9.5 L11.5 2 M9.5 9.5 L4.5 2"/>',
    "edit-copy": '<rect x="5.5" y="5.5" width="8" height="8.5"/><path d="M10.5 3.5 V1.5 H2.5 V11 H4.5"/>',
    "edit-paste": '<path d="M5 3 H2.5 V14.5 H13.5 V3 H11"/><rect x="5.5" y="1.5" width="5" height="3"/>',
    "edit-rename": '<path d="M10 2.5 L13.5 6 L6 13.5 H2.5 V10 Z M8.5 4 L12 7.5"/>',
    "edit-delete": '<path d="M2.5 4 H13.5 M6 4 V1.8 H10 V4 M3.8 4 L4.6 14.5 H11.4 L12.2 4 M6.7 7 V11.5 M9.3 7 V11.5"/>',
    "trash-empty": '<path d="M2.5 4 H13.5 M6 4 V1.8 H10 V4 M3.8 4 L4.6 14.5 H11.4 L12.2 4 M6 7.5 L10 11.5 M10 7.5 L6 11.5"/>',
    "edit-duplicate": '<rect x="5.5" y="5.5" width="8" height="8.5"/><path d="M10.5 3.5 V1.5 H2.5 V11 H4.5 M9.5 7.5 V12 M7.25 9.75 H11.75"/>',
    "edit-copy-path": '<rect x="5.5" y="5.5" width="8" height="8.5"/><path d="M10.5 3.5 V1.5 H2.5 V11 H4.5 M8 12 L11 7.5"/>',
    "edit-undo": '<path d="M5.5 2.5 L2.5 5.5 L5.5 8.5 M2.5 5.5 H10 A3.5 3.5 0 0 1 10 12.5 H6"/>',
    "edit-redo": '<path d="M10.5 2.5 L13.5 5.5 L10.5 8.5 M13.5 5.5 H6 A3.5 3.5 0 0 0 6 12.5 H10"/>',
    "edit-clear": '<path d="M5.5 3.5 H14.5 V12.5 H5.5 L1.5 8 Z M8 6 L12 10 M12 6 L8 10"/>',
    "edit-clear-history": '<circle cx="7.5" cy="8" r="5.5"/><path d="M7.5 5 V8 L9.5 9.5 M11.5 11.5 L14.5 14.5 M14.5 11.5 L11.5 14.5"/>',
    "edit-find": '<circle cx="6.5" cy="6.5" r="4.5"/><path d="M10 10 L14.5 14.5"/>',
    "system-search": '<circle cx="6.5" cy="6.5" r="4.5"/><path d="M10 10 L14.5 14.5"/>',
    "edit-find-replace": '<circle cx="6" cy="6" r="4"/><path d="M9 9 L11.5 11.5 M9.5 14.5 H14.5 V10.5 M12.5 12.5 L14.5 10.5"/>',
    "edit-select-all": '<path d="M1.5 1.5 H14.5 V14.5 H1.5 Z" stroke-dasharray="2 1.5"/><path d="M4.5 8 L7 10.5 L11.5 5.5"/>',
    "edit-select-none": '<path d="M1.5 1.5 H14.5 V14.5 H1.5 Z" stroke-dasharray="2 1.5"/>',
    "edit-select-invert": '<rect x="1.5" y="1.5" width="13" height="13"/><path d="M1.5 14.5 L14.5 1.5"/>',
    "edit-select": '<path d="M3.5 1.5 V13 L6.5 10 L9 14.5 L11 13.5 L8.5 9 H12.5 Z"/>',
    "list-add": '<path d="M8 2 V14 M2 8 H14"/>',
    "list-remove": '<path d="M2 8 H14"/>',
    "folder-new": '<path d="M1.5 3 H6 L7.5 4.8 H14.5 V13.5 H1.5 Z M8 7 V11.5 M5.75 9.25 H10.25"/>',
    "folder-add": '<path d="M1.5 3 H6 L7.5 4.8 H14.5 V13.5 H1.5 Z M8 7 V11.5 M5.75 9.25 H10.25"/>',
    "document-new": '<path d="M3.5 1.5 H9.5 L12.5 4.5 V14.5 H3.5 Z M8 7 V12 M5.5 9.5 H10.5"/>',
    "document-open": '<path d="M1.5 13.5 V2.5 H6 L7.5 4.2 H13 V6.5 M1.5 13.5 L4 6.5 H15 L12.5 13.5 Z"/>',
    "document-edit": '<path d="M3.5 14.5 H2 V1.5 H8.5 L11.5 4.5 V6 M8 14.5 L13.5 9 L15 10.5 L9.5 16 H8 Z"/>',
    "document-preview": '<path d="M7 14.5 H2.5 V1.5 H8.5 L11.5 4.5 V7"/><circle cx="11" cy="11.5" r="2.5"/><path d="M13 13.5 L15 15.5"/>',
    "document-properties": '<rect x="2" y="2" width="12" height="12"/><path d="M8 7 V11.5 M8 4.5 V5.2"/>',
    "documentinfo": '<rect x="2" y="2" width="12" height="12"/><path d="M8 7 V11.5 M8 4.5 V5.2"/>',
    "help-about": '<circle cx="8" cy="8" r="6.5"/><path d="M8 7 V11.5 M8 4.5 V5.2"/>',
    "document-compare": '<rect x="1.5" y="1.5" width="6" height="13"/><rect x="8.5" y="1.5" width="6" height="13"/><path d="M3.5 5 H5.5 M10.5 5 H12.5 M3.5 8 H5.5 M10.5 8 H12.5"/>',
    "document-share": '<circle cx="12" cy="3.5" r="2"/><circle cx="4" cy="8" r="2"/><circle cx="12" cy="12.5" r="2"/><path d="M5.8 7 L10.2 4.5 M5.8 9 L10.2 11.5"/>',
    "send-to": '<path d="M9 1.5 H14.5 V7 M14.5 1.5 L7 9 M12 9.5 V14.5 H1.5 V4 H6.5"/>',
    "mail-send": '<path d="M1.5 7 L14.5 1.5 L10 14.5 L7.5 9 Z M7.5 9 L14.5 1.5"/>',
    "mail-message-new": '<rect x="1.5" y="3.5" width="13" height="9"/><path d="M1.5 3.5 L8 9 L14.5 3.5"/>',
    "go-previous": '<path d="M14 8 H2.5 M7 3.5 L2.5 8 L7 12.5"/>',
    "go-next": '<path d="M2 8 H13.5 M9 3.5 L13.5 8 L9 12.5"/>',
    "go-up": '<path d="M8 14 V2.5 M3.5 7 L8 2.5 L12.5 7"/>',
    "go-down": '<path d="M8 2 V13.5 M3.5 9 L8 13.5 L12.5 9"/>',
    "go-home": '<path d="M1.5 7.5 L8 1.8 L14.5 7.5 M3.5 6 V14.5 H12.5 V6 M6.5 14.5 V10 H9.5 V14.5"/>',
    "go-jump": '<path d="M2 13.5 V8 H12.5 M9 4.5 L12.5 8 L9 11.5 M14.5 3 V13"/>',
    "view-refresh": '<path d="M13.5 8 A5.5 5.5 0 1 1 11.5 3.8 M12 1 V4.3 H8.7"/>',
    "view-list-icons": '<rect x="2" y="2" width="5" height="5"/><rect x="9" y="2" width="5" height="5"/><rect x="2" y="9" width="5" height="5"/><rect x="9" y="9" width="5" height="5"/>',
    "view-list-details": '<rect x="1.5" y="2.5" width="2.5" height="2.5"/><rect x="1.5" y="6.75" width="2.5" height="2.5"/><rect x="1.5" y="11" width="2.5" height="2.5"/><path d="M6 3.75 H14.5 M6 8 H14.5 M6 12.25 H14.5"/>',
    "view-list-text": '<path d="M1.5 3.5 H14.5 M1.5 8 H14.5 M1.5 12.5 H14.5"/>',
    "view-list-tree": '<rect x="1.5" y="1.5" width="4" height="3"/><rect x="8.5" y="6.5" width="6" height="3"/><rect x="8.5" y="11.5" width="6" height="3"/><path d="M3.5 4.5 V13 H8.5 M3.5 8 H8.5"/>',
    "view-preview": '<rect x="1.5" y="2.5" width="13" height="11"/><path d="M9.5 2.5 V13.5 M3.5 5.5 H7 M3.5 8 H7"/>',
    "view-split-left-right": '<rect x="1.5" y="2.5" width="13" height="11"/><path d="M8 2.5 V13.5"/>',
    "view-sort": '<path d="M4.5 13.5 V2.5 M2 5 L4.5 2.5 L7 5 M11.5 2.5 V13.5 M9 11 L11.5 13.5 L14 11"/>',
    "view-sort-ascending": '<path d="M4 13.5 V2.5 M1.5 5 L4 2.5 L6.5 5 M8.5 3.5 H10.5 M8.5 8 H12.5 M8.5 12.5 H14.5"/>',
    "view-sort-descending": '<path d="M4 2.5 V13.5 M1.5 11 L4 13.5 L6.5 11 M8.5 3.5 H14.5 M8.5 8 H12.5 M8.5 12.5 H10.5"/>',
    "view-visible": '<path d="M1 8 Q8 0.5 15 8 Q8 15.5 1 8 Z"/><circle cx="8" cy="8" r="2.2"/>',
    "visibility": '<path d="M1 8 Q8 0.5 15 8 Q8 15.5 1 8 Z"/><circle cx="8" cy="8" r="2.2"/>',
    "view-hidden": '<path d="M1 8 Q8 0.5 15 8 Q8 15.5 1 8 Z M2.5 13.5 L13.5 2.5"/>',
    "view-history": '<path d="M2.6 6 A5.8 5.8 0 1 1 2.6 10 M1.5 3.5 V6.5 H4.5 M8 5 V8 L10.2 9.6"/>',
    "view-calendar": '<rect x="1.5" y="3" width="13" height="11.5"/><path d="M1.5 6.5 H14.5 M4.5 1 V4.5 M11.5 1 V4.5"/><rect x="4" y="9" width="2" height="2"/>',
    "view-more-symbolic": '<rect x="7" y="2" width="2" height="2"/><rect x="7" y="7" width="2" height="2"/><rect x="7" y="12" width="2" height="2"/>',
    "view-more-horizontal-symbolic": '<rect x="2" y="7" width="2" height="2"/><rect x="7" y="7" width="2" height="2"/><rect x="12" y="7" width="2" height="2"/>',
    "overflow-menu": '<rect x="2" y="7" width="2" height="2"/><rect x="7" y="7" width="2" height="2"/><rect x="12" y="7" width="2" height="2"/>',
    "application-menu": '<path d="M1.5 3.5 H14.5 M1.5 8 H14.5 M1.5 12.5 H14.5"/>',
    "tab-new": '<path d="M1.5 14.5 V3.5 H7 L8.5 5.5 H14.5 V14.5 Z M8 8 V12.5 M5.75 10.25 H10.25"/>',
    "window-new": '<rect x="1.5" y="2.5" width="13" height="11"/><path d="M1.5 5.5 H14.5 M8 7.5 V12 M5.75 9.75 H10.25"/>',
    "bookmark-new": '<path d="M3.5 1.5 H12.5 V14.5 L8 11 L3.5 14.5 Z M8 4 V8.5 M5.75 6.25 H10.25"/>',
    "bookmark-remove": '<path d="M3.5 1.5 H12.5 V14.5 L8 11 L3.5 14.5 Z M5.75 6.25 H10.25"/>',
    "pin": '<path d="M5.5 1.5 H10.5 M6.5 1.5 V6 L4 9 H12 L9.5 6 V1.5 M8 9 V14.5"/>',
    "window-pin": '<path d="M5.5 1.5 H10.5 M6.5 1.5 V6 L4 9 H12 L9.5 6 V1.5 M8 9 V14.5"/>',
    "window-unpin": '<path d="M5.5 1.5 H10.5 M6.5 1.5 V6 L4 9 H12 L9.5 6 V1.5 M8 9 V14.5 M1.5 1.5 L14.5 14.5"/>',
    "tag": '<path d="M1.5 1.5 H8 L14.5 8 L8 14.5 L1.5 8 Z"/><rect x="4.5" y="4.5" width="2" height="2"/>',
    "insert-link": '<path d="M6.5 9.5 L9.5 6.5 M7 4 L9 2 H12 L14 4 V7 L12 9 M9 12 L7 14 H4 L2 12 V9 L4 7"/>',
    "media-eject": '<path d="M8 2 L14 9 H2 Z M2 12.5 H14"/>',
    "media-mount": '<rect x="1.5" y="8.5" width="13" height="6"/><path d="M8 1.5 V7 M5.5 4 L8 1.5 L10.5 4"/><rect x="11" y="11" width="1.5" height="1.5"/>',
    "media-playback-start": '<path d="M3.5 2 L13.5 8 L3.5 14 Z"/>',
    "object-rotate-left": '<path d="M2.5 6 A5.8 5.8 0 1 1 3.4 11.5 M2 2.5 V6.5 H6"/>',
    "object-rotate-right": '<path d="M13.5 6 A5.8 5.8 0 1 0 12.6 11.5 M14 2.5 V6.5 H10"/>',
    "transform-move": '<path d="M8 1.5 V14.5 M1.5 8 H14.5 M6 3.5 L8 1.5 L10 3.5 M6 12.5 L8 14.5 L10 12.5 M3.5 6 L1.5 8 L3.5 10 M12.5 6 L14.5 8 L12.5 10"/>',
    "archive-extract": '<path d="M1.5 5.5 H14.5 V14.5 H1.5 Z M1.5 5.5 L3 1.5 H13 L14.5 5.5 M8 12.5 V7.5 M5.75 9.75 L8 7.5 L10.25 9.75"/>',
    "extract-archive": '<path d="M1.5 5.5 H14.5 V14.5 H1.5 Z M1.5 5.5 L3 1.5 H13 L14.5 5.5 M8 12.5 V7.5 M5.75 9.75 L8 7.5 L10.25 9.75"/>',
    "archive-insert": '<path d="M1.5 5.5 H14.5 V14.5 H1.5 Z M1.5 5.5 L3 1.5 H13 L14.5 5.5 M8 7.5 V12.5 M5.75 10.25 L8 12.5 L10.25 10.25"/>',
    "application-exit": '<path d="M9.5 4.5 V1.5 H1.5 V14.5 H9.5 V11.5 M5.5 8 H14.5 M11.5 5 L14.5 8 L11.5 11"/>',
    "update-none": '<circle cx="8" cy="8" r="6.5"/><path d="M5 8 L7.2 10.2 L11 6"/>',
    "system-software-update": '<path d="M8 1.5 V9.5 M5 6.5 L8 9.5 L11 6.5 M1.5 10.5 V14.5 H14.5 V10.5"/>',
    "edit-undo-history": '<path d="M2.6 6 A5.8 5.8 0 1 1 2.6 10 M1.5 3.5 V6.5 H4.5 M8 5 V8 L10.2 9.6"/>',
    "kde-open": '<path d="M9 1.5 H14.5 V7 M14.5 1.5 L7 9 M12 9.5 V14.5 H1.5 V4 H6.5"/>',
    "dialog-close": '<path d="M3 3 L13 13 M13 3 L3 13"/>',
    "window-close": '<path d="M3 3 L13 13 M13 3 L3 13"/>',
    "zoom-in": '<circle cx="6.5" cy="6.5" r="4.5"/><path d="M10 10 L14.5 14.5 M6.5 4.5 V8.5 M4.5 6.5 H8.5"/>',
    "zoom-out": '<circle cx="6.5" cy="6.5" r="4.5"/><path d="M10 10 L14.5 14.5 M4.5 6.5 H8.5"/>',
    "view-filter": '<path d="M1.5 2.5 H14.5 L9.5 8.5 V14 L6.5 12.5 V8.5 Z"/>',
}


def _gear16(cx=8, cy=8, ro=6.6, ri=5, teeth=8):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4) - math.pi / 2
        r = ro if (i % 4) in (1, 2) else ri
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}"/><circle cx="{cx}" cy="{cy}" r="2"/>'


A["configure"] = _gear16()
A["system-run"] = _gear16()
A["preferences-other"] = _gear16()


def action_svg(p, ink):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
            f'<style id="current-color-scheme" type="text/css">.ColorScheme-Text {{ color:{ink}; }}</style>'
            '<g class="ColorScheme-Text" fill="none" stroke="currentColor" stroke-width="1.25" '
            f'stroke-linecap="square" stroke-linejoin="miter">{p}</g></svg>\n')


# ------------------------------------------------------------------------------------------------ Schreiben
INDEX = """[Icon Theme]
Name={name}
Comment=Flache, eckige Symbole für Neo Explorer und KDE Plasma – gelbe Ordner, Dateitypen mit Kürzel ({desc})
Inherits={inherits}
Example=folder
DisplayDepth=32
Directories=scalable/actions,scalable/places,scalable/devices,scalable/devices-small,scalable/mimetypes,scalable/mimetypes-small

[scalable/actions]
Size=16
MinSize=8
MaxSize=512
Type=Scalable
Context=Actions

[scalable/places]
Size=64
MinSize=8
MaxSize=512
Type=Scalable
Context=Places

[scalable/devices]
Size=64
MinSize=8
MaxSize=512
Type=Scalable
Context=Devices

[scalable/devices-small]
Size=16
MinSize=8
MaxSize=31
Type=Scalable
Context=Devices

[scalable/mimetypes]
Size=64
MinSize=32
MaxSize=512
Type=Scalable
Context=MimeTypes

[scalable/mimetypes-small]
Size=16
MinSize=8
MaxSize=31
Type=Scalable
Context=MimeTypes
"""


def write_theme(name, mode):
    out = ROOT / name
    if out.exists():
        shutil.rmtree(out)
    for d in ("actions", "places", "devices", "devices-small", "mimetypes", "mimetypes-small"):
        (out / "scalable" / d).mkdir(parents=True)
    inherits = "breeze,hicolor" if mode == "light" else "breeze-dark,breeze,hicolor"
    (out / "index.theme").write_text(INDEX.format(name=name, inherits=inherits,
                                                  desc="für helle Oberflächen" if mode == "light" else "für dunkle Oberflächen"))
    for n, s in PLACES.items():
        (out / "scalable/places" / f"{n}.svg").write_text(s)
    for n, s in DEVICES.items():
        (out / "scalable/devices" / f"{n}.svg").write_text(s)
    for n, s in DEVICES_SMALL.items():
        (out / "scalable/devices-small" / f"{n}.svg").write_text(s)
    for n, (label, ck, g) in MIME.items():
        col = C[ck]
        (out / "scalable/mimetypes" / f"{n}.svg").write_text(MIME_CACHE.setdefault(n, mime_large(label, col, g)))
        (out / "scalable/mimetypes-small" / f"{n}.svg").write_text(mime_small(col, g))
    for n, p in A.items():
        (out / "scalable/actions" / f"{n}.svg").write_text(action_svg(p, INK[mode]))
    return out


MIME_CACHE = {}

if __name__ == "__main__":
    a = write_theme("Neo11", "light")
    b = write_theme("Neo11-Dark", "dark")
    total = len(PLACES) + len(DEVICES) + len(MIME) * 2 + len(A)
    print(f"Neo11 und Neo11-Dark geschrieben: {len(PLACES)} Orte, {len(DEVICES)} Geräte, {len(MIME)} Dateitypen "
          f"(+ kleine Fassungen), {len(A)} Bedienelemente – {total} Dateien je Paket")
