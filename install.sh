#!/usr/bin/env bash
# Installiert oder aktualisiert das Icon-Theme „Neo11 Silber“ für den aktuellen Benutzer.
#   ./install.sh               → mit den zuletzt gewählten Einstellungen
#   ./install.sh 75            → Motive füllen 75 % der Fläche (Standard 90)
#   ./install.sh --silber      → alles silbern (ursprünglicher Stil)
#   ./install.sh --farbe       → Ordner gelb, Dateitypen farbig, Programme silbern (Standard)
#   ./install.sh --blatt-farbig | --blatt-gross | --blatt-klein   → Aussehen der Dateitypen
#   ./install.sh --medien-neonote | --medien-normal               → Musik/Video im NeoNote-Look oder normal
# Alles lässt sich kombinieren, wird gemerkt und kann auch in Neo Settings
# (Personalisierung ▸ Neo11-Symbole) umgestellt werden.
set -e
cd "$(dirname "$(readlink -f "$0")")"

if [ "$(id -u)" -eq 0 ]; then
  echo "Bitte nicht als root bzw. mit sudo starten – das Theme wird für deinen Benutzer installiert."
  exit 1
fi

CONF="$HOME/.config/neo11-icons.conf"
STIL=farbe; SEITE=farbig; MEDIEN=neonote; BILDER=neo11; GROESSE=90
# alte Merker übernehmen
[ -f "$HOME/.config/neo11-silber-groesse" ] && GROESSE="$(cat "$HOME/.config/neo11-silber-groesse")"
[ -f "$HOME/.config/neo11-silber-stil" ] && STIL="$(cat "$HOME/.config/neo11-silber-stil")"
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"

for arg in "$@"; do
  case "$arg" in
    --silber) STIL=silber ;;
    --farbe|--farbig) STIL=farbe ;;
    --blatt-farbig) SEITE=farbig ;;
    --blatt-gross) SEITE=gross ;;
    --blatt-klein) SEITE=klein ;;
    --medien-neonote) MEDIEN=neonote ;;
    --medien-normal) MEDIEN=normal ;;
    --bilder-neo11) BILDER=neo11 ;;
    --bilder-normal) BILDER=normal ;;
    *) GROESSE="$arg" ;;
  esac
done
if ! [[ "$GROESSE" =~ ^[0-9]+$ ]] || [ "$GROESSE" -lt 40 ] || [ "$GROESSE" -gt 100 ]; then
  echo "Bitte eine Größe zwischen 40 und 100 angeben, z. B. ./install.sh 75"
  exit 1
fi

mkdir -p "$HOME/.config"
# weitere Schlüssel (z. B. navigation=neo11 aus Neo Settings) behalten
EXTRA="$( [ -f "$CONF" ] && grep -vE '^(STIL|SEITE|MEDIEN|BILDER|GROESSE)=' "$CONF" || true )"
printf 'STIL=%s\nSEITE=%s\nMEDIEN=%s\nBILDER=%s\nGROESSE=%s\n' "$STIL" "$SEITE" "$MEDIEN" "$BILDER" "$GROESSE" > "$CONF"
[ -n "$EXTRA" ] && printf '%s\n' "$EXTRA" >> "$CONF"
rm -f "$HOME/.config/neo11-silber-groesse" "$HOME/.config/neo11-silber-stil"

# Werkzeuge ablegen, damit Neo Settings das Theme später neu erzeugen kann
WERKZEUG="$HOME/.local/share/neo11-icons/tools"
mkdir -p "$WERKZEUG"
cp tools/generate.py tools/protect.py tools/apply.sh "$WERKZEUG/"
chmod +x "$WERKZEUG/apply.sh"
# flache Symbole „Neo11“ für Neo Explorer gleich mit
./install-neo11.sh

"$WERKZEUG/apply.sh"
echo "Fertig! Aktivieren: Systemeinstellungen ▸ Farben & Design ▸ Symbole ▸ „Neo11 Silber“"
echo "Umstellen geht auch in Neo Settings ▸ Personalisierung ▸ Neo11-Symbole."
echo "Programme wie Neo Explorer oder Dolphin einmal neu starten, damit sie die neuen Symbole zeigen."
