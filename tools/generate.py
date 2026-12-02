#!/usr/bin/env python3
"""Erzeugt das Icon-Theme „Neo11 Silber“. Aufruf: python3 tools/generate.py [Größe in %, Standard 90]

Stil über die Umgebungsvariable NEO11_STIL:
  farbe  (Standard) – Programme silbern, Ordner gelb wie bei Windows 11, Dateitypen mit farbigem Motiv
  silber            – alles silbern (ursprünglicher Stil)
"""
import math, os, sys, shutil, pathlib

PERCENT = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(os.environ["NEO11_OUT"]) if os.environ.get("NEO11_OUT") else ROOT / "Neo11-Silber"
G, D, M, W = "url(#g)", "#1c1c1c", "#8f8f8f", "#ffffff"
FARBE = os.environ.get("NEO11_STIL", "farbe") != "silber"

def svg(body):
    s = (PERCENT / 100.0) * 32 / 26          # Motive sind auf 26 px (3..29) gezeichnet
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="3" x2="0" y2="29"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#a9a9a9"/></linearGradient><linearGradient id="y" gradientUnits="userSpaceOnUse" x1="0" y1="12" x2="0" y2="27"><stop offset="0" stop-color="#ffd966"/><stop offset="1" stop-color="#f4b82c"/></linearGradient></defs>
<g transform="translate(16 16) scale({s:.4f}) translate(-16 -16)">
{body}
</g>
</svg>
'''

def st(d, w=2, c=D, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'

def gear_path(cx=16, cy=16, ro=13, ri=10.3, teeth=8):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4) - math.pi / 2
        r = ro if (i % 4) in (1, 2) else ri
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{G}" stroke="{G}" stroke-width="1.2" stroke-linejoin="round"/>'

def star(cx, cy, r, c=D):
    pts = []
    for i in range(10):
        a = math.pi * i / 5 - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{c}" stroke-linejoin="round"/>'

PAGE = f'<path d="M8 3h11l6 6v18a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="{G}"/><path d="M19 3v6h6" fill="{D}" opacity=".25"/>'
TERM = f'<rect x="3" y="5.5" width="26" height="21" rx="3" fill="{G}"/>'

GLYPHS = {
 "terminal": TERM + st("M8 12l4 4-4 4", 2.2) + f'<rect x="14" y="18.9" width="9" height="2.2" rx="1.1" fill="{D}"/>',
 "terminal-cursor": TERM + st("M8 12l4 4-4 4", 2.2) + f'<rect x="14.5" y="12" width="4.5" height="8" rx="1" fill="{D}"/>',
 "code": PAGE + st("M13 14l-3.5 3.5 3.5 3.5", 2) + st("M19 14l3.5 3.5-3.5 3.5", 2),
 "gear": gear_path() + f'<circle cx="16" cy="16" r="4.6" fill="{D}"/>',
 "update": st("M26.5 16a10.5 10.5 0 1 1-3.1-7.4", 3, G) + f'<polygon points="25.5,3.5 26.3,11.5 18.5,10" fill="{G}" stroke="{G}" stroke-width="1" stroke-linejoin="round"/>' + st("M16 10v9.5", 2.6, G) + st("M12 15.5l4 4 4-4", 2.6, G),
 "help-book": f'<rect x="6" y="3" width="20" height="26" rx="2.5" fill="{G}"/><rect x="9" y="3" width="1.6" height="26" fill="{D}" opacity=".35"/>' + st("M14.2 12.5a3 3 0 1 1 4.3 2.7c-1 .5-1.8 1.2-1.8 2.3v.6", 2) + f'<circle cx="16.7" cy="21.6" r="1.25" fill="{D}"/>',
 "activity": f'<rect x="3" y="5" width="26" height="22" rx="3" fill="{G}"/>' + st("M6.5 18h4.5l2.5-7 3.5 11 2.5-7h6", 2),
 "bars": TERM + ''.join(f'<rect x="{x}" y="{23-h}" width="4" height="{h}" rx="1" fill="{D}"/>' for x, h in ((8.5, 6), (14, 12), (19.5, 9))),
 "layers": ''.join(f'<rect x="4" y="{y}" width="24" height="6.4" rx="3.2" fill="{c}"/><circle cx="23.8" cy="{y+3.2}" r="1.2" fill="{D}"/>' for y, c in ((4.5, G), (12.8, G), (21.1, M))),
 "restore": st("M6.3 12.5A10.5 10.5 0 1 1 7.6 22.6", 3, G) + f'<polygon points="2.8,8.6 10.2,10.4 4.6,15.8" fill="{G}" stroke="{G}" stroke-width="1" stroke-linejoin="round"/>' + st("M16 10v6.5l4.2 2.6", 2.4, G),
 "welcome": f'<path d="M6 4.5h20a3 3 0 0 1 3 3v12.5a3 3 0 0 1-3 3H14l-6 5v-5H6a3 3 0 0 1-3-3V7.5a3 3 0 0 1 3-3z" fill="{G}"/>' + star(16, 13.8, 5.4),
 "package": f'<path d="M4.5 10.5l11.5 5.6 11.5-5.6v12.6L16 29 4.5 23.1z" fill="{G}"/><path d="M4.5 10.5L16 4.6l11.5 5.9L16 16.1z" fill="{W}"/><path d="M16 16.1V29" stroke="{D}" stroke-width=".9" opacity=".4"/><path d="M10 7.5l11.5 5.8" stroke="{D}" stroke-width="1.6" opacity=".35"/>',
 "bag": f'<path d="M6.5 11h19l-1.4 15.8a2.3 2.3 0 0 1-2.3 2.1H10.2a2.3 2.3 0 0 1-2.3-2.1z" fill="{G}"/>' + st("M11.5 11V9a4.5 4.5 0 0 1 9 0v2", 2.4, G) + f'<circle cx="11.5" cy="14.5" r="1.2" fill="{D}"/><circle cx="20.5" cy="14.5" r="1.2" fill="{D}"/>',
 "cloud": f'<path d="M9.5 25a6.5 6.5 0 0 1-.9-12.9A8.5 8.5 0 0 1 24.4 11a7 7 0 0 1-.2 14z" fill="{G}"/>',
 "layout": f'<rect x="3" y="5" width="26" height="22" rx="3" fill="{G}"/><rect x="6" y="9.5" width="8" height="14" rx="1.2" fill="{D}" opacity=".55"/><rect x="16" y="9.5" width="10" height="6" rx="1.2" fill="{D}" opacity=".55"/><rect x="16" y="17.5" width="10" height="6" rx="1.2" fill="{D}" opacity=".55"/>',
 "globe": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><ellipse cx="16" cy="16" rx="5.4" ry="12.8" fill="none" stroke="{D}" stroke-width="1.5"/>' + st("M3.2 16h25.6M5.2 9.6h21.6M5.2 22.4h21.6", 1.5),
 "compass": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><circle cx="16" cy="16" r="10.2" fill="none" stroke="{D}" stroke-width="1" opacity=".35"/><polygon points="22,10 17.9,17.9 10,22 14.1,14.1" fill="{D}"/><circle cx="16" cy="16" r="1.6" fill="{W}"/>',
 "chip": ''.join(f'<rect x="{p}" y="3.5" width="2" height="4" rx=".8" fill="{G}"/><rect x="{p}" y="24.5" width="2" height="4" rx=".8" fill="{G}"/><rect x="3.5" y="{p}" width="4" height="2" rx=".8" fill="{G}"/><rect x="24.5" y="{p}" width="4" height="2" rx=".8" fill="{G}"/>' for p in (10.5, 15, 19.5)) + f'<rect x="7.5" y="7.5" width="17" height="17" rx="2.6" fill="{G}"/><rect x="12" y="12" width="8" height="8" rx="1.3" fill="{D}"/>',
 "gpu": f'<rect x="3" y="7.5" width="26" height="15" rx="2.2" fill="{G}"/><circle cx="12" cy="15" r="5" fill="{D}"/><circle cx="12" cy="15" r="1.7" fill="{G}"/>' + st("M20 11.5v7M23 11.5v7M26 11.5v7", 1.4) + f'<rect x="6" y="22.5" width="13" height="3.6" rx="1" fill="{M}"/>',
 "translate": f'<path d="M6 3.5h12a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3h-7l-4.5 3.5v-3.5H6a3 3 0 0 1-3-3v-8a3 3 0 0 1 3-3z" fill="{G}"/><path d="M15.5 13.5h10.5a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H25v3.2l-4-3.2h-5.5a3 3 0 0 1-3-3v-7a3 3 0 0 1 3-3z" fill="{M}"/>' + st("M8.5 14.5l3.5-8.5 3.5 8.5M9.9 11.6h4.2", 1.8),
 "tree": f'<rect x="11.5" y="3" width="9" height="6.5" rx="1.6" fill="{G}"/>' + ''.join(f'<rect x="{x}" y="22.5" width="8" height="6.5" rx="1.6" fill="{G}"/>' for x in (3, 12, 21)) + st("M16 9.5v6M7 15.5h18M7 15.5v7M16 15.5v7M25 15.5v7", 2, G),
 "play-circle": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><polygon points="13,10 23,16 13,22" fill="{D}" stroke="{D}" stroke-width="1.2" stroke-linejoin="round"/>',
 "play-rect": f'<rect x="3" y="6" width="26" height="20" rx="3" fill="{G}"/><polygon points="13.5,11 21,16 13.5,21" fill="{D}" stroke="{D}" stroke-width="1.2" stroke-linejoin="round"/>',
 "clapper": f'<rect x="4" y="13" width="24" height="15" rx="2.2" fill="{G}"/><path d="M4.3 8.3l22-4.3 1 5.2-22 4.3z" fill="{G}"/>' + st("M9 7.3l2.6 4.2M14.5 6.2l2.6 4.2M20 5.2l2.6 4.2", 1.8) + st("M8 18h16M8 22.5h10", 1.6),
 "camera": f'<rect x="3" y="9" width="18" height="14" rx="3" fill="{G}"/><polygon points="22,14 29,10 29,22 22,18" fill="{G}" stroke="{G}" stroke-width="1" stroke-linejoin="round"/><circle cx="8" cy="13" r="1.5" fill="{D}"/>',
 "webcam": f'<circle cx="16" cy="13" r="9.5" fill="{G}"/><circle cx="16" cy="13" r="4.3" fill="{D}"/><circle cx="17.3" cy="11.7" r="1.4" fill="{G}"/>' + st("M16 22.5v4.5M10.5 28h11", 2.6, G),
 "note": st("M12.5 22V9l12-2.8v13", 2.4, G) + f'<ellipse cx="9.7" cy="22.4" rx="3.6" ry="2.8" fill="{G}"/><ellipse cx="21.7" cy="19.6" rx="3.6" ry="2.8" fill="{G}"/>',
 "kernel": f'<polygon points="16,3 27.3,9.5 27.3,22.5 16,29 4.7,22.5 4.7,9.5" fill="{G}" stroke="{G}" stroke-width="1.5" stroke-linejoin="round"/><circle cx="16" cy="16" r="5.6" fill="{D}"/><circle cx="16" cy="16" r="2.2" fill="{G}"/>',
 "gauge": st("M4.5 22a11.5 11.5 0 0 1 23 0", 3.2, G) + st("M16 22l6.2-7.2", 2.4, G) + f'<circle cx="16" cy="22" r="2.8" fill="{G}"/>' + st("M8.3 13.8l1.6 1.4M16 10.4v2.1M23.7 13.8l-1.6 1.4", 1.8, G),
 "diff": f'<rect x="3" y="4.5" width="11.5" height="21" rx="2" fill="{G}"/><rect x="17.5" y="6.5" width="11.5" height="21" rx="2" fill="{M}"/>' + st("M7.5 16h17M10.5 13l-3 3 3 3M21.5 13l3 3-3 3", 2),
 "archive": f'<rect x="4" y="8" width="24" height="20" rx="2.5" fill="{G}"/><rect x="3" y="4" width="26" height="6" rx="2" fill="{W}"/><rect x="12" y="13.5" width="8" height="2.6" rx="1.3" fill="{D}"/>',
 "folder": f'<path d="M3 9a2.5 2.5 0 0 1 2.5-2.5h7l2.5 2.5h11.5A2.5 2.5 0 0 1 29 11.5v13a2.5 2.5 0 0 1-2.5 2.5h-21A2.5 2.5 0 0 1 3 24.5z" fill="{G}"/><rect x="3" y="12" width="26" height="1.4" fill="{D}" opacity=".35"/>',
 "pie": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><path d="M17.5 14.5V2.6a12.8 12.8 0 0 1 11.2 15.4z" fill="{M}" stroke="{D}" stroke-width="1"/><circle cx="16" cy="16" r="4.3" fill="{D}"/>',
 "image": f'<rect x="3" y="5" width="26" height="22" rx="3" fill="{G}"/><polygon points="6,24 13,14 18,20.5 21,17 26,24" fill="{D}" stroke="{D}" stroke-width="1" stroke-linejoin="round"/><circle cx="21.5" cy="11" r="2.6" fill="{D}"/>',
 "pen-page": PAGE + f'<path d="M11 25l1-4.2 8.5-8.5 3.2 3.2-8.5 8.5z" fill="{D}"/>',
 "text-page": PAGE + st("M10.5 14h11M10.5 18h11M10.5 22h7", 1.8),
 "calculator": f'<rect x="6" y="3" width="20" height="26" rx="3" fill="{G}"/><rect x="9" y="6" width="14" height="5" rx="1.2" fill="{D}"/>' + ''.join(f'<rect x="{x}" y="{y}" width="3.4" height="3.4" rx=".9" fill="{D}"/>' for y in (14, 18.8, 23.6) for x in (9.2, 14.3, 19.4)),
 "phone": f'<rect x="9" y="2.5" width="14" height="27" rx="3" fill="{G}"/><rect x="11" y="6" width="10" height="17" rx="1.2" fill="{D}"/><circle cx="16" cy="26" r="1.3" fill="{D}"/>',
 "info": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><circle cx="16" cy="9.8" r="1.9" fill="{D}"/><rect x="14.3" y="13.5" width="3.4" height="10" rx="1.7" fill="{D}"/>',
 "menu-edit": f'<rect x="3" y="4" width="21" height="24" rx="3" fill="{G}"/>' + ''.join(f'<circle cx="7.5" cy="{y}" r="1.2" fill="{D}"/><rect x="10.5" y="{y-0.8}" width="10" height="1.6" rx=".8" fill="{D}"/>' for y in (10, 15, 20)) + f'<path d="M19.5 29l1-4.2 7-7 3.2 3.2-7 7z" fill="{W}" stroke="{D}" stroke-width="1"/>',
 "wallet": f'<path d="M7 8.5l13.5-4.2 1.6 4.2z" fill="{M}"/><rect x="3" y="8" width="26" height="19" rx="3" fill="{G}"/><rect x="17" y="13.5" width="12" height="8" rx="2" fill="{D}" opacity=".55"/><circle cx="21.2" cy="17.5" r="1.6" fill="{G}"/>',
 "drive": f'<rect x="3" y="8" width="26" height="16" rx="3" fill="{G}"/><rect x="6" y="12" width="10" height="4" rx="1" fill="{D}"/><rect x="17" y="12" width="5" height="4" rx="1" fill="{D}" opacity=".5"/><circle cx="24.5" cy="19.5" r="1.3" fill="{D}"/>' + st("M6 20.5h9", 1.4),
 "smiley": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><circle cx="11.8" cy="13" r="1.7" fill="{D}"/><circle cx="20.2" cy="13" r="1.7" fill="{D}"/>' + st("M10.3 18.5a6.2 6.2 0 0 0 11.4 0", 2),
 "screenshot": st("M4 11V6.5A2.5 2.5 0 0 1 6.5 4H11M21 4h4.5A2.5 2.5 0 0 1 28 6.5V11M28 21v4.5a2.5 2.5 0 0 1-2.5 2.5H21M11 28H6.5A2.5 2.5 0 0 1 4 25.5V21", 3, G) + f'<circle cx="16" cy="16" r="5" fill="{G}"/><circle cx="16" cy="16" r="2.1" fill="{D}"/>',
 "key": f'<circle cx="10.5" cy="16" r="5.6" fill="none" stroke="{G}" stroke-width="3.4"/><rect x="15.5" y="14.3" width="13" height="3.4" rx="1.2" fill="{G}"/><rect x="21.5" y="17" width="2.8" height="4.2" rx=".8" fill="{G}"/><rect x="25.5" y="17" width="2.8" height="5.6" rx=".8" fill="{G}"/>',
 "mail": f'<rect x="3" y="7" width="26" height="18" rx="3" fill="{G}"/>' + st("M4.8 9.3l11.2 8.2 11.2-8.2", 1.9),
 "sliders-h": st("M5 9h22M5 16h22M5 23h22", 2.2, G) + ''.join(f'<circle cx="{x}" cy="{y}" r="3.1" fill="{W}" stroke="{D}" stroke-width="1.2"/>' for x, y in ((11, 9), (21, 16), (14.5, 23))),
 "sliders-v": st("M9 5v22M16 5v22M23 5v22", 2.2, G) + ''.join(f'<rect x="{x-3}" y="{y-2}" width="6" height="4" rx="1.2" fill="{W}" stroke="{D}" stroke-width="1.2"/>' for x, y in ((9, 19), (16, 10), (23, 15))),
 "knobs": f'<circle cx="10" cy="11.5" r="6.5" fill="{G}"/><circle cx="22" cy="20.5" r="6.5" fill="{G}"/>' + st("M10 11.5l-2.8-3.6M22 20.5l3.6-2.8", 1.9),
 "speaker": f'<polygon points="4,12 9.5,12 16,6.5 16,25.5 9.5,20 4,20" fill="{G}" stroke="{G}" stroke-width="1.2" stroke-linejoin="round"/>' + st("M20 12a5.5 5.5 0 0 1 0 8M23.5 8.5a10.5 10.5 0 0 1 0 15", 2.4, G),
 "nodes": st("M16 16L8 8M16 16l8-8M16 16v8.5", 2.2, G) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{G}"/>' for x, y, r in ((8, 8, 3.6), (24, 8, 3.6), (16, 25, 3.6), (16, 16, 4.6))) + f'<circle cx="16" cy="16" r="1.8" fill="{D}"/>',
 "gamepad": f'<path d="M9.5 9.5h13a7 7 0 0 1 6.6 9.2l-1.5 4.7a3.5 3.5 0 0 1-5.8 1.4L18.6 22h-5.2l-3.2 2.8a3.5 3.5 0 0 1-5.8-1.4l-1.5-4.7A7 7 0 0 1 9.5 9.5z" fill="{G}"/>' + f'<rect x="8.6" y="12.2" width="2.4" height="7" rx=".8" fill="{D}"/><rect x="6.3" y="14.5" width="7" height="2.4" rx=".8" fill="{D}"/><circle cx="21.5" cy="13.6" r="1.4" fill="{D}"/><circle cx="24.5" cy="16.4" r="1.4" fill="{D}"/>',
 "remote": f'<rect x="3" y="4" width="26" height="18" rx="2.5" fill="{G}"/><rect x="13" y="22" width="6" height="3.6" fill="{G}"/><rect x="9" y="25.5" width="14" height="2.6" rx="1.3" fill="{G}"/>' + st("M9 10.5h12M18 7.5l3 3-3 3M23 15.5H11M14 12.5l-3 3 3 3", 1.8),
 "tiles": ''.join(f'<rect x="{3+i*9.35:.2f}" y="{3+j*9.35:.2f}" width="7.3" height="7.3" rx="2" fill="#e8e8e8"/>' for i in range(3) for j in range(3)),
}


# ── Etappe 2: Ordner, Laufwerke, Dateitypen ────────────────────────────────
FOLDER_BASE = GLYPHS["folder"]
def em(body, x=16, y=19.6, sc=1.0):
    return f'<g transform="translate({x} {y}) scale({sc})">{body}</g>'
E = {
 "lines": ''.join(f'<rect x="-4.5" y="{y}" width="{w}" height="1.5" rx=".75" fill="{D}"/>' for y, w in ((-3.2, 9), (-0.75, 9), (1.7, 6))),
 "picture": f'<polygon points="-5,3.5 -1.5,-1.5 1,1.6 2.5,0 5,3.5" fill="{D}" stroke="{D}" stroke-linejoin="round"/><circle cx="2.8" cy="-3" r="1.5" fill="{D}"/>',
 "note": st("M-1.5 2.6V-3.8l5-1.2v6", 1.5) + f'<ellipse cx="-3" cy="2.8" rx="1.8" ry="1.4" fill="{D}"/><ellipse cx="2" cy="1.6" rx="1.8" ry="1.4" fill="{D}"/>',
 "down": st("M0 -4.5v7M-3.5 0l3.5 3.5 3.5-3.5", 2),
 "play": f'<polygon points="-2.6,-4 4.2,0 -2.6,4" fill="{D}" stroke="{D}" stroke-width="1" stroke-linejoin="round"/>',
 "monitor": f'<rect x="-5" y="-4.2" width="10" height="6.4" rx="1" fill="{D}"/><rect x="-2.5" y="3.2" width="5" height="1.4" rx=".7" fill="{D}"/>',
 "house": f'<path d="M0 -4.8L5.2 -0.6V4.4H1.6V1.2h-3.2v3.2H-5.2V-0.6z" fill="{D}" stroke="{D}" stroke-width=".6" stroke-linejoin="round"/>',
 "cloud": f'<path d="M-2.6 3.6a2.9 2.9 0 0 1-.4-5.8 3.8 3.8 0 0 1 7.1-.5 3.1 3.1 0 0 1-.2 6.3z" fill="{D}"/>',
 "net": st("M0 0L-3.6 -3.2M0 0l3.6-3.2M0 0v3.8", 1.3) + ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{D}"/>' for x, y in ((-3.6, -3.2), (3.6, -3.2), (0, 3.8), (0, 0))),
 "question": st("M-1.9 -1.8a2 2 0 1 1 2.9 1.8c-.7.3-1.1.8-1.1 1.5v.3", 1.6) + f'<circle cx="-.1" cy="3.6" r=".95" fill="{D}"/>',
 "prompt": st("M-4.5 -2.5l3 2.5-3 2.5", 1.6) + f'<rect x="0" y="1.6" width="4.5" height="1.6" rx=".8" fill="{D}"/>',
 "globe": f'<circle cx="0" cy="0" r="4.6" fill="none" stroke="{D}" stroke-width="1.3"/><ellipse cx="0" cy="0" rx="2" ry="4.6" fill="none" stroke="{D}" stroke-width="1.1"/>' + st("M-4.6 0h9.2", 1.1),
 "disc": f'<circle cx="0" cy="0" r="4.8" fill="{D}"/><circle cx="0" cy="0" r="1.4" fill="{G}"/>',
 "grid": f'<rect x="-5" y="-4" width="10" height="8" rx="1" fill="none" stroke="{D}" stroke-width="1.3"/>' + st("M-5 0h10M-1.6 -4v8", 1.1),
 "chart": ''.join(f'<rect x="{x}" y="{3.6-h}" width="2.4" height="{h}" rx=".6" fill="{D}"/>' for x, h in ((-4.4, 3.5), (-1.2, 6.5), (2, 5))),
 "zip": ''.join(f'<rect x="{-1.6 if i%2 else 0}" y="{-5+i*1.6:.1f}" width="1.6" height="1.6" fill="{D}"/>' for i in range(6)) + f'<rect x="-1.9" y="4.6" width="3.8" height="2.6" rx=".6" fill="{D}"/>',
 "gearsm": "",
 "pdfband": f'<rect x="-6" y="1.5" width="12" height="4.5" rx="1" fill="{D}"/>' + ''.join(f'<rect x="{x}" y="2.8" width="2.2" height="1.9" rx=".4" fill="{W}"/>' for x in (-4.3, -1.1, 2.1)) + ''.join(f'<rect x="-4.5" y="{y}" width="9" height="1.4" rx=".7" fill="{D}"/>' for y in (-4.5, -2)),
}
def _gear_small():
    pts = []
    for i in range(32):
        a = 2 * math.pi * i / 32
        r = 4.8 if (i % 4) in (1, 2) else 3.6
        pts.append(f"{r * math.cos(a):.2f},{r * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{D}"/><circle cx="0" cy="0" r="1.5" fill="{G}"/>'
E["gearsm"] = _gear_small()

# Farben im Stil von Windows 11 (nur im Stil „farbe“)
FOLDER_YELLOW = ('<path d="M3 9a2.5 2.5 0 0 1 2.5-2.5h7l2.5 2.5h11.5A2.5 2.5 0 0 1 29 11.5v13a2.5 2.5 0 0 1-2.5 2.5h-21A2.5 2.5 0 0 1 3 24.5z" fill="#e2a419"/>'
                 '<rect x="3" y="11.6" width="26" height="15.4" rx="2.5" fill="url(#y)"/>')
EMBLEM_COLOR = {
 "lines": "#5a5a5a", "doc": "#2b6cc4", "picture": "#138a7e", "note": "#d9620b", "play": "#7b45c9", "down": "#1f8a3c",
 "monitor": "#2b6cc4", "house": "#6b5a2a", "cloud": "#2b6cc4", "net": "#5a5a5a", "question": "#5a5a5a",
 "prompt": "#1f8a3c", "globe": "#2b6cc4", "disc": "#5a5a5a", "grid": "#1e7d45", "chart": "#c43e1c",
 "zip": "#a8741a", "gearsm": "#5a5a5a", "pdfband": "#c42b1c",
}
def emblem(name, color_default=D):
    body = E["lines" if name == "doc" else name]
    if FARBE:
        body = body.replace(D, EMBLEM_COLOR.get(name, color_default))
    return body

def folder(name):
    base = FOLDER_YELLOW if FARBE else FOLDER_BASE
    if not name:
        return base
    body = emblem(name)
    if FARBE:
        body = body.replace(G, "#ffe08a")   # helle Stellen im Motiv passend zum Gelb
    return base + em(body, 16, 19.6, 0.95)
SEITE = os.environ.get("NEO11_SEITE", "farbig")   # farbig | gross | klein (alter Stil)
MEDIEN = os.environ.get("NEO11_MEDIEN", "neonote") # neonote | normal – Musik/Video im Look von NeoNote
BILDER = os.environ.get("NEO11_BILDER", "neo11")   # neo11 | normal – Bilder im selben Stil (Rahmen, Formatkürzel)

# ── NeoNote-Look für Musik und Video ─────────────────────────────────────────
# Wie die Dateisymbole von NeoNote: helles Blatt, Doppelnote bzw. Filmstreifen als blaue
# Neonröhre und unten das Formatkürzel (MP3, FLAC, MKV …). Bis 31 px ohne Kürzel, damit
# es in der Listenansicht klar bleibt.
NN_BLUE = "#2f86e0"
NN_NOTE_D = "M45.4 72.0L45.4 72.0L45.2 73.2L44.8 74.4L44.3 75.5L43.6 76.6L42.8 77.7L41.8 78.8L40.7 79.8L39.5 80.7L38.1 81.5L36.7 82.2L35.3 82.7L34.0 83.2L32.7 83.5L31.4 83.7L30.2 83.8L28.9 83.8L27.8 83.6L26.6 83.4L25.6 83.1L24.6 82.7L23.7 82.2L22.9 81.6L22.2 80.9L21.6 80.2L21.1 79.3L20.8 78.2L20.6 77.1L20.6 76.0L20.8 74.8L21.2 73.6L21.7 72.5L22.4 71.4L23.2 70.3L24.2 69.2L25.3 68.2L26.5 67.3L27.9 66.5L29.3 65.8L30.7 65.3L32.0 64.8L33.3 64.5L34.6 64.3L35.8 64.2L37.1 64.2L38.2 64.4L39.4 64.6L40.4 64.9L41.4 65.3L42.3 65.8L42.5 65.9L42.5 29.0L81.0 20.0L81.0 64.0L79.4 64.0L79.4 64.0L79.2 65.2L78.8 66.4L78.3 67.5L77.6 68.6L76.8 69.7L75.8 70.8L74.7 71.8L73.5 72.7L72.1 73.5L70.7 74.2L69.3 74.7L68.0 75.2L66.7 75.5L65.4 75.7L64.2 75.8L62.9 75.8L61.8 75.6L60.6 75.4L59.6 75.1L58.6 74.7L57.7 74.2L56.9 73.6L56.2 72.9L55.6 72.2L55.1 71.3L54.8 70.2L54.6 69.1L54.6 68.0L54.8 66.8L55.2 65.6L55.7 64.5L56.4 63.4L57.2 62.3L58.2 61.2L59.3 60.2L60.5 59.3L61.9 58.5L63.3 57.8L64.7 57.3L66.0 56.8L67.3 56.5L68.6 56.3L69.8 56.2L71.1 56.2L72.2 56.4L73.4 56.6L74.4 56.9L75.4 57.3L76.3 57.8L76.5 57.9L76.5 32.1L47.0 38.9L47.0 72.0L45.4 72.0Z"
NN_NOTE_INNER = "M46 34.5L77.5 27"
NN_NOTE_BOX = (20.585, 20.0, 60.415, 63.768)
NN_FILM_BOX = (-50.0, -39.0, 100.0, 78.0)
def _nn_film_paths():
    holes = "".join(f'<rect x="{-42 + i * 18.875:.2f}" y="{y}" width="8.5" height="8.58" rx="2.5"/>'
                    for i in range(5) for y in (-33.54, 24.96))
    return '<rect x="-50" y="-39" width="100" height="78" rx="12"/>' + holes
NN_FILM_TRI = "-10.92,-14.3 16.12,0 -10.92,14.3"

AUDIO_LABELS = {
 "audio-mpeg": "MP3", "audio-mp3": "MP3", "audio-flac": "FLAC", "audio-x-flac": "FLAC", "audio-ogg": "OGG",
 "audio-x-vorbis+ogg": "OGG", "audio-opus": "OPUS", "audio-x-opus+ogg": "OPUS", "audio-mp4": "M4A", "audio-x-m4a": "M4A",
 "audio-x-m4b": "M4B", "audio-aac": "AAC", "audio-x-aac": "AAC", "audio-wav": "WAV", "audio-x-wav": "WAV",
 "audio-x-ms-wma": "WMA", "audio-x-ape": "APE", "audio-x-wavpack": "WV", "audio-x-aiff": "AIFF", "audio-x-musepack": "MPC",
 "audio-x-tta": "TTA", "audio-x-matroska": "MKA", "audio-ac3": "AC3", "audio-vnd.dts": "DTS", "audio-x-speex": "SPX",
 "audio-x-dsf": "DSF", "audio-x-dff": "DFF", "audio-amr": "AMR", "audio-basic": "AU", "audio-x-mpegurl": "M3U",
 "audio-x-scpls": "PLS", "audio-x-generic": "",
}
VIDEO_LABELS = {
 "video-mp4": "MP4", "video-x-m4v": "M4V", "video-x-matroska": "MKV", "video-webm": "WEBM", "video-x-msvideo": "AVI",
 "video-avi": "AVI", "video-quicktime": "MOV", "video-x-ms-wmv": "WMV", "video-x-ms-asf": "ASF", "video-x-flv": "FLV",
 "video-mpeg": "MPG", "video-mp2t": "TS", "video-3gpp": "3GP", "video-ogg": "OGV", "video-dv": "DV", "video-x-generic": "",
}

IMAGE_LABELS = {
 "image-jpeg": "JPG", "image-png": "PNG", "image-webp": "WEBP", "image-gif": "GIF", "image-svg+xml": "SVG",
 "image-bmp": "BMP", "image-tiff": "TIFF", "image-heif": "HEIC", "image-heic": "HEIC", "image-avif": "AVIF",
 "image-x-xcf": "XCF", "image-vnd.adobe.photoshop": "PSD", "image-x-psd": "PSD", "image-x-icon": "ICO",
 "image-vnd.microsoft.icon": "ICO", "image-jxl": "JXL", "image-x-canon-cr2": "RAW", "image-x-nikon-nef": "RAW",
 "image-x-sony-arw": "RAW", "image-x-adobe-dng": "DNG", "image-x-dcraw": "RAW", "image-x-generic": "",
}
NN_IMAGE = "#1fa9d8"      # Bilder: türkisblau (eigener Entwurf, passend zur Bild-Farbe #2fb8e0)

def nn_media(kind, label, small):
    """Ein Medien-Dateisymbol im NeoNote-Stil (32er-Raster)."""
    if small:
        L, T, R, B, fold = 3.75, 1.0, 28.25, 31.0, 8.0
    else:
        L, T, R, B, fold = 5.0, 1.75, 27.0, 30.25, 6.5
    rad = 1.75
    page_d = (f"M{L+rad} {T}L{R-fold} {T}L{R} {T+fold}L{R} {B-rad}Q{R} {B} {R-rad} {B}L{L+rad} {B}"
              f"Q{L} {B} {L} {B-rad}L{L} {T+rad}Q{L} {T} {L+rad} {T}Z")
    ear_d = (f"M{R-fold} {T}L{R-fold} {T+fold-rad*.6}Q{R-fold} {T+fold} {R-fold+rad*.6} {T+fold}L{R} {T+fold}Z")
    out = ('<defs><linearGradient id="nnp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
           '<stop offset="1" stop-color="#eef1f5"/></linearGradient><linearGradient id="nne" x1="0" y1="1" x2="1" y2="0">'
           '<stop offset="0" stop-color="#dfe4ea"/><stop offset="1" stop-color="#f7f9fb"/></linearGradient></defs>')
    sw = 0.8 if small else 0.45
    out += f'<path d="{page_d}" fill="url(#nnp)" stroke="#b9c1cc" stroke-width="{sw}"/>'
    out += f'<path d="{ear_d}" fill="url(#nne)" stroke="#b9c1cc" stroke-width="{sw}" stroke-linejoin="round"/>'
    cx = (L + R) / 2
    cy = 16.75 if (small or not label) else 13.5
    col = NN_IMAGE if kind == "image" else NN_BLUE
    if kind == "audio":
        bx, by, bw, bh = NN_NOTE_BOX
        target = 18.75 if small else 14.0
        shape = f'<path d="{NN_NOTE_D}"/><path d="{NN_NOTE_INNER}"/>'
    elif kind == "image":
        # Bilderrahmen mit Bergen und Sonne
        bx, by, bw, bh = (-50.0, -39.0, 100.0, 78.0)
        target = 21.0 if small else 16.0
        shape = ('<rect x="-50" y="-39" width="100" height="78" rx="12"/>'
                 '<path d="M-40 27 L-12 -4 L6 14 L18 2 L40 27"/>'
                 '<circle cx="20" cy="-16" r="9"/>')
    else:
        bx, by, bw, bh = NN_FILM_BOX
        target = 21.0 if small else 16.0
        shape = _nn_film_paths()
    k = target / max(bw, bh * 1.1)
    tf = f"translate({cx} {cy}) scale({k:.4f}) translate({-(bx + bw / 2):.2f} {-(by + bh / 2):.2f})"
    layers = []
    if not small:
        for w, a in ((1.75, .07), (1.125, .12), (0.75, .18)):
            layers.append(f'<g fill="none" stroke="{col}" stroke-opacity="{a}" stroke-width="{w / k:.2f}" stroke-linecap="round" stroke-linejoin="round">{shape}</g>')
    tube = (1.125 if small else 0.65) / k
    layers.append(f'<g fill="none" stroke="{col}" stroke-width="{tube:.2f}" stroke-linecap="round" stroke-linejoin="round">{shape}</g>')
    if kind == "video":
        layers.append(f'<polygon points="{NN_FILM_TRI}" fill="{NN_BLUE}"/>')
    if not small:
        hl = shape.split("<path d=\"" + NN_NOTE_INNER)[0] if kind == "audio" else shape.split("<rect x=\"-42")[0]
        layers.append(f'<g fill="none" stroke="#ffffff" stroke-opacity=".67" stroke-width="{0.175 / k:.2f}" stroke-linejoin="round">{hl}</g>')
    out += f'<g transform="{tf}">' + "".join(layers) + "</g>"
    if label and not small:
        fs = 4.25 if len(label) <= 3 else 3.75 if len(label) == 4 else 3.125
        tw = len(label) * fs * 0.66
        bwid, bhei = max(tw + 3.75, 11.5), 5.75
        top = B - 2.75 - bhei
        out += f'<rect x="{cx - bwid / 2:.2f}" y="{top:.2f}" width="{bwid:.2f}" height="{bhei}" rx="{bhei / 2}" fill="{col}"/>'
        out += (f'<text x="{cx:.2f}" y="{top + bhei / 2 + fs * 0.36:.2f}" text-anchor="middle" font-family="Noto Sans, Inter, DejaVu Sans, sans-serif" '
                f'font-weight="bold" font-size="{fs}" fill="#ffffff">{label}</text>')
    return out

NN_ACTIVE = lambda: FARBE and MEDIEN == "neonote"

def page(name):
    """Dateityp-Symbol. Damit man die Typen auch in der kleinen Listenansicht (16 px) erkennt:
    farbig  – Blatt in der Typfarbe mit großem weißem Motiv
    gross   – silbernes Blatt mit großem farbigem Motiv
    klein   – silbernes Blatt mit kleinem Motiv (ursprünglicher Stil)"""
    if not FARBE or SEITE == "klein":
        return PAGE + em(emblem(name), 16, 18.5, 1.05)
    if SEITE == "gross":
        return PAGE + em(emblem(name), 15.5, 18.5, 1.55)
    col = EMBLEM_COLOR.get(name, "#5a5a5a")
    body = E["lines" if name == "doc" else name].replace(W, col).replace(G, col).replace(D, "#ffffff")
    sheet = (f'<path d="M8 3h11l6 6v18a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="{col}"/>'
             f'<path d="M19 3v4a2 2 0 0 0 2 2h4z" fill="#ffffff" opacity=".45"/>')
    return sheet + em(body, 15.5, 18.5, 1.5)

GLYPHS.update({
 "f-home-silver": FOLDER_BASE + em(E["house"], 16, 19.6, 0.95),   # „user-home“ bleibt silbern (Startmenü, Bedienelemente)
 "f-plain": folder(None), "f-docs": folder("lines"), "f-pics": folder("picture"), "f-music": folder("note"), "f-videos": folder("play"),
 "f-down": folder("down"), "f-desk": folder("monitor"), "f-home": folder("house"), "f-cloud": folder("cloud"), "f-net": folder("net"),
 "trash": f'<rect x="5" y="6" width="22" height="3.2" rx="1.4" fill="{G}"/><rect x="12.5" y="3" width="7" height="3.6" rx="1.2" fill="{G}"/><path d="M7 10.6h18l-1.5 16.2a2.3 2.3 0 0 1-2.3 2.1H10.8a2.3 2.3 0 0 1-2.3-2.1z" fill="{G}"/>' + st("M12.5 14.5v10M16 14.5v10M19.5 14.5v10", 1.6),
 "trash-full": f'<path d="M9 9.5l3-6 6 2.4-1.2 4z" fill="{M}"/><path d="M15.5 9l6-5 3 3.6-2.6 2.6z" fill="{W}"/><rect x="5" y="8" width="22" height="3" rx="1.4" fill="{G}"/><path d="M7 12.2h18l-1.4 14.6a2.3 2.3 0 0 1-2.3 2.1H10.7a2.3 2.3 0 0 1-2.3-2.1z" fill="{G}"/>' + st("M12.5 15.5v9.5M16 15.5v9.5M19.5 15.5v9.5", 1.6),
 "ssd": f'<rect x="4" y="5" width="24" height="22" rx="3" fill="{G}"/><rect x="8" y="9" width="9" height="9" rx="1.4" fill="{D}"/><rect x="19" y="9" width="5" height="4" rx="1" fill="{D}" opacity=".55"/><rect x="19" y="14" width="5" height="4" rx="1" fill="{D}" opacity=".55"/>' + st("M8 22.5h16", 1.4),
 "usb": f'<rect x="11" y="3" width="10" height="7" rx="1" fill="{M}"/><rect x="13" y="5" width="2" height="2" fill="{D}"/><rect x="17" y="5" width="2" height="2" fill="{D}"/><rect x="8.5" y="9.5" width="15" height="19.5" rx="3" fill="{G}"/><circle cx="16" cy="23" r="1.4" fill="{D}"/>',
 "optical": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/><circle cx="16" cy="16" r="9.2" fill="none" stroke="{D}" stroke-width=".8" opacity=".3"/><circle cx="16" cy="16" r="4.6" fill="{D}" opacity=".35"/><circle cx="16" cy="16" r="2.1" fill="{D}"/>',
 "m-text": page("lines"), "m-image": page("picture"), "m-audio": page("note"), "m-video": page("play"),
 "m-pdf": page("pdfband"), "m-archive": page("zip"), "m-script": page("prompt"), "m-exec": page("gearsm"),
 "m-doc": page("doc"), "m-iso": page("disc"), "m-html": page("globe"), "m-sheet": page("grid"), "m-slides": page("chart"), "m-unknown": page("question"),
})

GLYPHS.update({
 "run": f'<rect x="3" y="5" width="26" height="22" rx="3" fill="{G}"/><rect x="3" y="9" width="26" height="1.4" fill="{D}" opacity=".35"/><circle cx="6.5" cy="7" r=".9" fill="{D}"/><polygon points="13,13.5 21.5,18.5 13,23.5" fill="{D}" stroke="{D}" stroke-width="1.2" stroke-linejoin="round"/>',
 "help": f'<circle cx="16" cy="16" r="12.8" fill="{G}"/>' + st("M12.4 12.6a3.7 3.7 0 1 1 5.3 3.3c-1.2.6-1.9 1.4-1.9 2.7v.6", 2.6) + f'<circle cx="15.8" cy="23.2" r="1.6" fill="{D}"/>',
})

PLACES_EXTRA = {
 "folder": "f-plain", "inode-directory": "f-plain", "folder-documents": "f-docs", "folder-pictures": "f-pics", "folder-images": "f-pics",
 "folder-music": "f-music", "folder-sound": "f-music", "folder-videos": "f-videos", "folder-video": "f-videos",
 "folder-download": "f-down", "folder-downloads": "f-down", "folder-desktop": "f-desk",
 "user-home": "f-home-silver", "folder-home": "f-home", "folder-cloud": "f-cloud", "folder-network": "f-net", "folder-remote": "f-net", "network-workgroup": "f-net",
 "user-trash": "trash", "trash-empty": "trash", "user-trash-full": "trash-full", "trash-full": "trash-full",
}
DEVICES = {
 "drive-harddisk": "drive", "drive-harddisk-solidstate": "ssd", "drive-removable-media": "usb", "drive-removable-media-usb": "usb",
 "drive-removable-media-usb-pendrive": "usb", "media-flash": "usb", "drive-optical": "optical", "media-optical": "optical",
}
MIMETYPES = {
 "document": "m-text", "text-plain": "m-text", "text-x-generic": "m-text", "application-x-zerosize": "m-text",
 "image-x-generic": "m-image", "image-png": "m-image", "image-jpeg": "m-image", "image-svg+xml": "m-image", "image-gif": "m-image", "image-webp": "m-image",
 "audio-x-generic": "m-audio", "audio-mpeg": "m-audio", "audio-flac": "m-audio", "audio-x-flac": "m-audio", "audio-ogg": "m-audio", "audio-x-wav": "m-audio",
 "video-x-generic": "m-video", "video-mp4": "m-video", "video-x-matroska": "m-video", "video-webm": "m-video",
 "application-pdf": "m-pdf",
 "application-x-archive": "m-archive", "application-zip": "m-archive", "application-x-7z-compressed": "m-archive", "application-x-rar": "m-archive",
 "application-x-compressed-tar": "m-archive", "application-x-tar": "m-archive", "application-gzip": "m-archive", "package-x-generic": "m-archive",
 "text-x-script": "m-script", "application-x-shellscript": "m-script", "text-x-python": "m-script",
 "application-x-executable": "m-exec", "application-x-sharedlib": "m-exec",
 "application-x-cd-image": "m-iso", "application-x-iso9660-image": "m-iso",
 "text-html": "m-html", "application-xhtml+xml": "m-html",
 "x-office-document": "m-doc", "application-vnd.oasis.opendocument.text": "m-doc", "application-msword": "m-doc",
 "application-vnd.openxmlformats-officedocument.wordprocessingml.document": "m-doc",
 "x-office-spreadsheet": "m-sheet", "application-vnd.oasis.opendocument.spreadsheet": "m-sheet", "text-csv": "m-sheet",
 "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet": "m-sheet",
 "x-office-presentation": "m-slides", "application-vnd.oasis.opendocument.presentation": "m-slides",
 "application-vnd.openxmlformats-officedocument.presentationml.presentation": "m-slides",
 "unknown": "m-unknown", "application-octet-stream": "m-unknown",
}

APPS = {
 "Alacritty": "terminal", "utilities-terminal": "terminal", "org.kde.konsole": "terminal",
 "micro": "terminal-cursor", "gvim": "code", "vim": "code",
 "cachy-update-blue": "update", "assistant": "help-book",
 "btop": "bars", "utilities-system-monitor": "activity", "org.kde.plasma-systemmonitor": "activity",
 "btrfs-assistant": "layers", "LimineSnapperSync": "restore",
 "org.cachyos.hello": "welcome", "cachyos-pi": "package", "shelly": "bag",
 "Nextcloud": "cloud", "nextcloud": "cloud", "designer": "layout", "linguist": "translate",
 "firefox": "compass", "vivaldi": "globe", "internet-web-browser": "globe",
 "io.github.thetumultuousunicornofdarkness.cpu-x": "chip", "cpu-x": "chip",
 "preferences-system": "gear", "systemsettings": "gear", "nvidia-settings": "gpu",
 "hwloc": "tree", "mpv": "play-circle", "haruna": "play-rect", "vlc": "clapper",
 "qvidcap": "camera", "qv4l2": "webcam", "neonote": "note",
 "org.cachyos.KernelManager": "kernel", "org.cachyos.scx-manager": "gauge",
 "org.gnome.Meld": "diff", "ark": "archive", "org.kde.ark": "archive",
 "org.kde.dolphin": "folder", "system-file-manager": "folder", "filelight": "pie", "gwenview": "image",
 "kate": "pen-page", "kwrite": "text-page", "accessories-calculator": "calculator",
 "kdeconnect": "phone", "hwinfo": "info", "kmenuedit": "menu-edit", "kwalletmanager": "wallet",
 "partitionmanager": "drive", "preferences-desktop-emoticons": "smiley", "spectacle": "screenshot",
 "keepassxc": "key", "org.mozilla.Thunderbird": "mail", "thunderbird": "mail",
 "org.pulseaudio.pavucontrol": "sliders-h", "qasmixer": "sliders-v", "qashctl": "knobs", "qasconfig": "speaker",
 "qdbusviewer": "nodes", "steam": "gamepad", "hoptodesk": "remote",
}
APPS.update({"system-run": "run", "help-browser": "help", "help-contents": "help", "help-about": "info", "system-help": "help"})
# Eigene Symbole für die persönlichen Ordner in der Explorer-Navigation (wie bei Windows 11):
# farbige Kachel mit weißem Motiv – im Stil „silber“ silberne Kachel mit dunklem Motiv
NAV = {"desktop": ("monitor", "#2b6cc4"), "downloads": ("down", "#1f8a3c"), "documents": ("lines", "#3a6fb0"),
       "pictures": ("picture", "#138a7e"), "music": ("note", "#d9620b"), "videos": ("play", "#7b45c9"),
       "home": ("house", "#6b6b6b")}
def nav_tile(emblem_name, color):
    body = E[emblem_name]
    if FARBE:
        body = body.replace(W, color).replace(G, color).replace(D, "#ffffff")
        tile = f'<rect x="3" y="3" width="26" height="26" rx="6.5" fill="{color}"/>'
    else:
        tile = f'<rect x="3" y="3" width="26" height="26" rx="6.5" fill="{G}"/>'
    return tile + em(body, 16, 16, 1.9)
for _n, (_e, _c) in NAV.items():
    GLYPHS[f"nav-{_n}"] = nav_tile(_e, _c)
PLACES_EXTRA.update({f"neo11-nav-{_n}": f"nav-{_n}" for _n in NAV})

PLACES = {**PLACES_EXTRA, "start-here": "tiles", "start-here-kde": "tiles", "start-here-kde-symbolic": "tiles", "start-here-kde-plasma": "tiles"}

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    media = {**{n: ("audio", l) for n, l in AUDIO_LABELS.items()}, **{n: ("video", l) for n, l in VIDEO_LABELS.items()},
             **({n: ("image", l) for n, l in IMAGE_LABELS.items()} if BILDER == "neo11" else {})} if NN_ACTIVE() else {}
    for sub, table in (("apps", APPS), ("places", PLACES), ("devices", DEVICES), ("mimetypes", MIMETYPES)):
        d = OUT / "scalable" / sub
        d.mkdir(parents=True)
        for name, glyph in table.items():
            if sub == "mimetypes" and name in media:
                continue
            (d / f"{name}.svg").write_text(svg(GLYPHS[glyph]))
    if media:
        for sub, small in (("mimetypes-small", True), ("mimetypes-large", False)):
            d = OUT / "scalable" / sub
            d.mkdir(parents=True)
            for name, (kind, label) in media.items():
                (d / f"{name}.svg").write_text(svg(nn_media(kind, label, small)))
    (OUT / "index.theme").write_text(f"""[Icon Theme]
Name=Neo11 Silber
Comment=Weiß-silberne Programmsymbole passend zu Neo11Menu ({"farbige Ordner und Dateitypen" if FARBE else "alles silbern"}, Symbolgröße {PERCENT:.0f} %)
Inherits=breeze-dark,breeze,hicolor
Example=folder
DisplayDepth=32
Directories=scalable/apps,scalable/places,scalable/devices,scalable/mimetypes{",scalable/mimetypes-small,scalable/mimetypes-large" if NN_ACTIVE() else ""}

[scalable/apps]
Size=48
MinSize=8
MaxSize=512
Type=Scalable
Context=Applications

[scalable/places]
Size=48
MinSize=8
MaxSize=512
Type=Scalable
Context=Places

[scalable/devices]
Size=48
MinSize=8
MaxSize=512
Type=Scalable
Context=Devices

[scalable/mimetypes]
Size=48
MinSize=8
MaxSize=512
Type=Scalable
Context=MimeTypes
""" + ("""
[scalable/mimetypes-small]
Size=16
MinSize=8
MaxSize=31
Type=Scalable
Context=MimeTypes

[scalable/mimetypes-large]
Size=48
MinSize=32
MaxSize=512
Type=Scalable
Context=MimeTypes
""" if NN_ACTIVE() else ""))
    print(f"{len(APPS) + len(PLACES) + len(DEVICES) + len(MIMETYPES)} Symbole aus {len(GLYPHS)} Motiven erzeugt ({PERCENT:.0f} %, Stil {"farbe" if FARBE else "silber"}).")

if __name__ == "__main__":
    main()
