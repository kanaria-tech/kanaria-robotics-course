"""check.py deck.pptx ... : slides, notes, looping animations, alternative texts, size, forgotten markup"""
import io
import re
import sys
import zipfile

from PIL import Image

for f in sys.argv[1:]:
    z = zipfile.ZipFile(f)
    names = z.namelist()
    slides = [x for x in names if re.match(r'ppt/slides/slide\d+\.xml', x)]
    notes = [len(re.sub('<[^>]+>', '', z.read(x).decode())) for x in names if re.match(r'ppt/notesSlides/notesSlide\d+\.xml', x)]
    gifs = [x for x in names if x.endswith('.gif')]
    loops = {Image.open(io.BytesIO(z.read(x))).info.get('loop') for x in gifs}
    empty = sum(len(re.findall(r'<p:cNvPr [^>]*descr=""', z.read(x).decode())) for x in slides)
    size = sum(i.compress_size for i in z.infolist()) / 1e6
    text = ' '.join(re.sub('<[^>]+>', ' ', z.read(x).decode()) for x in slides)
    print(f)
    print(f'  {len(slides)} slides, {len(notes)} notes (shortest {min(notes)} characters), {len(gifs)} animations, loop {loops}, {empty} empty alternative texts, {size:.1f} MB')
    print('  forgotten markup:', re.findall(r'\*\*|\[\[|\]\]|undefined|NaN|TODO|lorem', text)[:5])
