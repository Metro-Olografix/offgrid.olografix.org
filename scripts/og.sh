#!/usr/bin/env bash
# Rigenera static/og.jpg, l'anteprima del sito per i social (1200 x 630).
# Fotografa la pagina /og/ (layouts/og.html): il titolo e il disegno della rete, senza altro testo.
#
# La pagina /og/ è una bozza, quindi il server va avviato con le bozze:
#   hugo server -D
# e in un altro terminale:
#   scripts/og.sh                              # legge http://localhost:1313/og/
#   scripts/og.sh http://localhost:1400/og/    # se il server sta su un'altra porta
# Servono Chromium e ImageMagick 7.
set -euo pipefail

url="${1:-http://localhost:1313/og/}"
qui="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

chromium="$(command -v chromium-browser || command -v chromium || true)"
[ -n "$chromium" ] || { echo "Chromium non trovato" >&2; exit 1; }

# La pagina è già 1200 x 630. Si fotografa a densità doppia e si riduce, così le linee sottili restano pulite.
"$chromium" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=1200,630 \
  --virtual-time-budget=3000 --screenshot="$tmp/og.png" "$url" >/dev/null 2>&1

magick "$tmp/og.png" -resize 1200x630! -quality 90 "$qui/static/og.jpg"

echo "Scritto $qui/static/og.jpg"
