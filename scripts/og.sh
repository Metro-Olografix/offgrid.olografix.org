#!/usr/bin/env bash
# Rigenera static/og.jpg, l'anteprima del sito per i social (1200 x 630).
# È una foto dell'apertura della home: titolo, frase e disegno della rete, senza la testata e senza i pulsanti.
#
# Uso: avviare `hugo server` in un altro terminale, poi
#   scripts/og.sh                          # legge http://localhost:1313/
#   scripts/og.sh http://localhost:1400/   # se il server sta su un'altra porta
# Servono Chromium e ImageMagick 7.
set -euo pipefail

url="${1:-http://localhost:1313/}"
qui="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

chromium="$(command -v chromium-browser || command -v chromium || true)"
[ -n "$chromium" ] || { echo "Chromium non trovato" >&2; exit 1; }

# La pagina a 1360 x 900 e a densità doppia. Il tempo virtuale lascia finire l'animazione delle onde.
"$chromium" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=1360,900 \
  --virtual-time-budget=8000 --screenshot="$tmp/home.png" "$url" >/dev/null 2>&1

# Si tiene la fascia dal titolo alla legenda del disegno, si allarga il nero ai lati fino al rapporto 1200:630
# (il fondo è nero pieno, quindi l'aggiunta non si vede) e si riduce alla misura finale.
magick "$tmp/home.png" -crop 2720x1610+0+160 +repage \
  -background black -gravity center -extent 3067x1610 \
  -resize 1200x630! -quality 88 "$qui/static/og.jpg"

echo "Scritto $qui/static/og.jpg"
