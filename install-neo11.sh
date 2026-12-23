#!/usr/bin/env bash
# Installiert die flachen Symbolpakete „Neo11“ (helle Oberfläche) und „Neo11-Dark“ (dunkle Oberfläche)
# für den aktuellen Benutzer. Neo Explorer nimmt sie automatisch (Optionen ▸ Darstellung ▸ Symbole).
set -e
cd "$(dirname "$(readlink -f "$0")")"
if [ "$(id -u)" -eq 0 ]; then
  echo "Bitte nicht als root bzw. mit sudo starten – die Symbole werden für deinen Benutzer installiert."
  exit 1
fi
ZIEL="$HOME/.local/share/icons"
mkdir -p "$ZIEL"
for t in Neo11 Neo11-Dark; do
  rm -rf "${ZIEL:?}/$t"
  cp -r "$t" "$ZIEL/$t"
done
rm -f "$HOME/.cache/icon-cache.kcache"
command -v kbuildsycoca6 >/dev/null 2>&1 && kbuildsycoca6 >/dev/null 2>&1 || true
echo "Neo11 und Neo11-Dark installiert (für Neo Explorer; auch systemweit wählbar unter Farben & Design ▸ Symbole)."
