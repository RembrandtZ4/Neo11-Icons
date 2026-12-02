#!/usr/bin/env bash
# Erzeugt „Neo11 Silber“ nach den gespeicherten Einstellungen neu und installiert es.
# Wird von install.sh und von Neo Settings (Personalisierung ▸ Neo11-Symbole) aufgerufen.
# Einstellungen: ~/.config/neo11-icons.conf
#   STIL=farbe|silber        Ordner gelb + farbige Dateitypen, oder alles silbern
#   SEITE=farbig|gross|klein Dateitypen: farbiges Blatt, großes Motiv oder kleines Motiv
#   MEDIEN=neonote|normal    Musik/Video im Look von NeoNote oder wie die anderen Dateitypen
#   BILDER=neo11|normal      Bilder im selben Stil (Rahmen mit Bergen, Formatkürzel) oder wie die anderen
#   GROESSE=40…100           wie viel der Fläche die Motive füllen (Standard 90)
set -e
HIER="$(dirname "$(readlink -f "$0")")"
CONF="$HOME/.config/neo11-icons.conf"
ZIEL="$HOME/.local/share/icons/Neo11-Silber"

STIL=farbe; SEITE=farbig; MEDIEN=neonote; BILDER=neo11; GROESSE=90
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
NEO11_STIL="$STIL" NEO11_SEITE="$SEITE" NEO11_MEDIEN="$MEDIEN" NEO11_BILDER="$BILDER" NEO11_OUT="$TMP/Neo11-Silber" \
  python3 "$HIER/generate.py" "$GROESSE" >/dev/null

rm -rf "$ZIEL"
mkdir -p "$(dirname "$ZIEL")"
cp -r "$TMP/Neo11-Silber" "$ZIEL"

# Original-Symbole schützen, die KDE sonst auf ein Silber-Symbol umbiegen würde
python3 "$HIER/protect.py" "$ZIEL" breeze-dark breeze

# Zwischenspeicher leeren und laufenden KDE-Programmen Bescheid geben
rm -f "$HOME/.cache/icon-cache.kcache"
command -v kbuildsycoca6 >/dev/null 2>&1 && kbuildsycoca6 >/dev/null 2>&1 || true
command -v dbus-send >/dev/null 2>&1 && dbus-send --session --type=signal /KIconLoader org.kde.KIconLoader.iconChanged int32:0 2>/dev/null || true
echo "Neo11 Silber: Stil $STIL, Dateitypen $SEITE, Medien $MEDIEN, Bilder $BILDER, Größe $GROESSE %"
