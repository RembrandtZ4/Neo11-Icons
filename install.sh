#!/usr/bin/env bash
# Installiert oder aktualisiert das Icon-Theme „Neo11 Silber“ für den aktuellen Benutzer.
#   ./install.sh        → mit der zuletzt gewählten Größe (Standard 90 %)
#   ./install.sh 75     → Motive füllen 75 % der Fläche; die Größe wird für spätere Updates gemerkt
#   ./install.sh --silber → alles silbern (ursprünglicher Stil)
#   ./install.sh --farbe  → Ordner gelb, Dateitypen farbig, Programme silbern (Standard)
#   Größe und Stil lassen sich kombinieren und werden gemerkt.
set -e
cd "$(dirname "$(readlink -f "$0")")"

ZIEL="$HOME/.local/share/icons/Neo11-Silber"
MERKER="$HOME/.config/neo11-silber-groesse"

if [ "$(id -u)" -eq 0 ]; then
  echo "Bitte nicht als root bzw. mit sudo starten – das Theme wird für deinen Benutzer installiert."
  exit 1
fi

STILMERKER="$HOME/.config/neo11-silber-stil"
GROESSE=""
STIL=""
for arg in "$@"; do
  case "$arg" in
    --silber) STIL="silber" ;;
    --farbe|--farbig) STIL="farbe" ;;
    *) GROESSE="$arg" ;;
  esac
done
if [ -z "$STIL" ] && [ -f "$STILMERKER" ]; then
  STIL="$(cat "$STILMERKER")"
fi
STIL="${STIL:-farbe}"

if [ -z "$GROESSE" ] && [ -f "$MERKER" ]; then
  GROESSE="$(cat "$MERKER")"
fi
GROESSE="${GROESSE:-90}"
if ! [[ "$GROESSE" =~ ^[0-9]+$ ]] || [ "$GROESSE" -lt 40 ] || [ "$GROESSE" -gt 100 ]; then
  echo "Bitte eine Größe zwischen 40 und 100 angeben, z. B. ./install.sh 75"
  exit 1
fi
mkdir -p "$HOME/.config"
echo "$GROESSE" > "$MERKER"
echo "$STIL" > "$STILMERKER"

QUELLE="Neo11-Silber"
if [ "$GROESSE" != "90" ] || [ "$STIL" != "farbe" ]; then
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  NEO11_STIL="$STIL" NEO11_OUT="$TMP/Neo11-Silber" python3 tools/generate.py "$GROESSE" >/dev/null
  QUELLE="$TMP/Neo11-Silber"
fi

rm -rf "$ZIEL"
mkdir -p "$HOME/.local/share/icons"
cp -r "$QUELLE" "$ZIEL"

# Original-Symbole schützen, die KDE sonst auf ein Silber-Symbol umbiegen würde
# (z. B. Lautstärke-Symbol → Musikdatei-Symbol)
python3 tools/protect.py "$ZIEL" breeze-dark breeze

# Symbol-Zwischenspeicher leeren, damit KDE die neuen Symbole sofort zeigt
rm -f "$HOME/.cache/icon-cache.kcache"
command -v kbuildsycoca6 >/dev/null 2>&1 && kbuildsycoca6 >/dev/null 2>&1 || true

if [ "$STIL" = "farbe" ]; then
  echo "Fertig! „Neo11 Silber“ ist mit ${GROESSE} % installiert – Ordner gelb, Dateitypen farbig (alles silbern: ./install.sh --silber)."
else
  echo "Fertig! „Neo11 Silber“ ist mit ${GROESSE} % installiert – alles silbern (farbige Ordner: ./install.sh --farbe)."
fi
echo "Aktivieren: Systemeinstellungen ▸ Farben & Design ▸ Symbole ▸ „Neo11 Silber“"
echo "Programme wie Neo Explorer oder Dolphin einmal neu starten, damit sie die neuen Symbole zeigen."
