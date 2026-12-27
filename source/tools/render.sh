#!/bin/bash
# render.sh deck.pptx [slides, e.g. 3-8]  ->  work/render/<deck>/s-NN.png (one per slide) and sheet-NN.jpg (6 slides each)
# Needs LibreOffice, poppler and the font Carlito. Safe to run several at once.
set -e
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
B=$(basename "$1" .pptx); O="$HERE/work/render/$B"
mkdir -p "$O"; rm -f "$O"/s-*.png "$O"/sheet-*.jpg
# LibreOffice sometimes hangs for hours on a Mac. So: own folders for every run, ten minutes at most, and a second try.
for TRY in 1 2; do
  PROF=$(mktemp -d); NEW=$(mktemp -d)
  perl -e 'alarm 600; exec @ARGV' soffice "-env:UserInstallation=file://$PROF" --headless --convert-to pdf --outdir "$NEW" "$1" >/dev/null 2>&1 || true
  rm -rf "$PROF"
  [ -s "$NEW/$B.pdf" ] && break
  echo "LibreOffice made no PDF of $B (try $TRY)" >&2
done
[ -s "$NEW/$B.pdf" ] || exit 1
mv -f "$NEW/$B.pdf" "$O/$B.pdf"; rmdir "$NEW"
N=$(pdfinfo "$O/$B.pdf" | awk '/^Pages/{print $2}'); A=1; Z=$N
[ -n "$2" ] && A=${2%-*} && Z=${2#*-}
STEP=$(( (Z - A) / 4 + 1 ))
for ((i = A; i <= Z; i += STEP)); do
  E=$((i + STEP - 1)); [ $E -gt $Z ] && E=$Z
  pdftoppm -png -r 72 -f $i -l $E "$O/$B.pdf" "$O/s" &
done; wait
"$HERE/source/.venv/bin/python" - "$O" <<'P'
import glob, sys
from PIL import Image
O = sys.argv[1]
fs = sorted(f for f in glob.glob(O + '/s-*.png') if ' ' not in f[len(O):])  # iCloud makes copies like "s-07 2.png"
for g in range(0, len(fs), 6):
    ims = [Image.open(f).convert('RGB') for f in fs[g:g + 6]]
    w, h = ims[0].size
    page = Image.new('RGB', (2 * w + 12, 3 * h + 24), (90, 90, 90))
    for k, im in enumerate(ims):
        page.paste(im, ((k % 2) * (w + 12), (k // 2) * (h + 12)))
    page.save(O + '/sheet-%02d.jpg' % (g // 6 + 1), quality=88)
print(len(fs), 'slides in', O)
P
