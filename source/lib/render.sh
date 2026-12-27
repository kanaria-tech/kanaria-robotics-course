#!/bin/bash
# render.sh deck.pptx  ->  /tmp/robotics/slides/<deck>/s-NN.jpg (one picture per slide) and g-NN.jpg (sheets of 6 slides). Needs LibreOffice and poppler.
B=$(basename "$1" .pptx); O=/tmp/robotics/slides/$B; rm -rf "$O"; mkdir -p "$O"
soffice --headless --convert-to pdf --outdir "$O" "$1" >/dev/null 2>&1
pdftoppm -jpeg -r 70 "$O/$B.pdf" "$O/s"
python3 - "$O" <<'P'
from PIL import Image
import glob, sys
O = sys.argv[1]
fs = sorted(glob.glob(O + '/s-*.jpg'))
for g in range(0, len(fs), 6):
    ims = [Image.open(f) for f in fs[g:g + 6]]
    w, h = ims[0].size
    page = Image.new('RGB', (2 * w + 12, 3 * h + 24), (90, 90, 90))
    for k, im in enumerate(ims):
        page.paste(im, ((k % 2) * (w + 12), (k // 2) * (h + 12)))
    page.save(O + '/g-%02d.jpg' % (g // 6 + 1), quality=88)
print(len(fs), 'slides', O)
P
