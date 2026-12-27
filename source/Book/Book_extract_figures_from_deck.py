"""extract.py DECK   (e.g. A2_1)  -> book/x/DECK/content.md, figures in book/fig/DECK/, charts in book/fig/DECK/sNN_chartK.pdf + .json
Every slide: title, text, tables, chart data, pictures with their alt texts, notes."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, glob, os, re, json, io
from pptx import Presentation
from pptx.util import Emu
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import Book_redraw_charts as charts

B = ROOT + '/Book/'
tag = sys.argv[1]
f = [x for x in glob.glob((ROOT + '/decks/*.pptx')) if os.path.basename(x).startswith(tag + '_')][0]
X = B + 'x/' + tag
F = B + 'fig/' + tag
os.makedirs(X, exist_ok=True)
os.makedirs(F, exist_ok=True)
p = Presentation(f)
W = p.slide_width


def md(par):
    o = ''
    for r in par.runs:
        t = r.text
        if r.font.bold and t.strip():
            t = '**' + t + '**'
        o += t
    return o.replace('****', '')


def flat(shs):
    for sh in shs:
        if sh.shape_type == 6:
            yield from flat(sh.shapes)
        else:
            yield sh


def alt(sh):
    e = sh._element.xpath('.//p:cNvPr')
    return (e[0].get('descr') or '') if e else ''


out = [f'# {os.path.basename(f)[:-5]}', '']
for i, s in enumerate(p.slides, 1):
    title = s.shapes.title.text_frame.text.strip() if s.shapes.title is not None and s.shapes.title.has_text_frame else ''
    if not title:
        tt = [q for q in flat(s.shapes) if q.has_text_frame and q.text_frame.text.strip()] if len(s.shapes) else []
        if tt:
            title = tt[0].text_frame.text.strip().replace('\n', ' ')
            skip = tt[0]._element
        else:
            skip = None
    else:
        skip = None
    out += ['', f'## [{i:02d}] {title}   <{s.slide_layout.name}>']
    k = c = 0
    for sh in flat(s.shapes):
        if sh == s.shapes.title or sh._element is skip:
            continue
        if getattr(sh, 'has_chart', False) and sh.has_chart:
            c += 1
            name = f's{i:02d}_chart{c}'
            try:
                d = charts.read(sh.chart)
                d['w'] = sh.width / W
                d['h'] = sh.height / W
                json.dump(d, open(f'{F}/{name}.json', 'w'), ensure_ascii=False, indent=1)
                charts.draw(d, f'{F}/{name}.pdf')
                out.append(
                    f'CHART {name}.pdf ({d["kind"]}) title={d["title"]!r} x={d["xt"]!r} y={d["yt"]!r} series='
                    + '; '.join(
                        f'{q["name"]}: {len(q["y"])} values'
                        + ((' ' + ', '.join(f'{a}={b}' for a, b in zip(d['cats'], q['y']))) if d['cats'] and len(q['y']) <= 14 else '')
                        for q in d['series']
                    )
                )
            except Exception as e:
                out.append(f'CHART {name} NOT READ: {e}')
        elif sh.shape_type == 13:
            k += 1
            im = sh.image
            name = f's{i:02d}_{"abcdefghijklmnopqrstuvwxyz"[k-1]}'
            a = alt(sh)
            if im.ext == 'gif':
                g = Image.open(io.BytesIO(im.blob))
                n = g.n_frames
                open(f'{F}/{name}.gif', 'wb').write(im.blob)
                g.seek(0)
                g.convert('RGB').save(f'{F}/{name}.png')
                out.append(f'ANIMATION {name}.gif {g.size[0]}x{g.size[1]}, {n} frames (frame 0 = end state, saved as {name}.png): {a}')
            else:
                q = Image.open(io.BytesIO(im.blob))
                small = sh.width < W * 0.06
                if small and q.size[0] < 400:
                    out.append(f'ICON: {a}')
                    continue
                open(f'{F}/{name}.{im.ext}', 'wb').write(im.blob)
                kind = (
                    'EQUATION picture (write it in LaTeX)'
                    if re.search(r'quation|ormula', a) or (q.mode in ('RGBA', 'LA') and q.size[1] < q.size[0] * 0.35 and sh.height < W * 0.09)
                    else 'PICTURE'
                )
                out.append(f'{kind} {name}.{im.ext} {q.size[0]}x{q.size[1]}: {a}')
        elif getattr(sh, 'has_table', False) and sh.has_table:
            rows = [[' '.join(md(q) for q in c_.text_frame.paragraphs) for c_ in r.cells] for r in sh.table.rows]
            out += ['TABLE'] + ['| ' + ' | '.join(r) + ' |' for r in rows]
        elif sh.has_text_frame and sh.text_frame.text.strip():
            ps = [md(q) for q in sh.text_frame.paragraphs if q.text.strip()]
            if len(ps) == 1 and re.fullmatch(r'\d{1,2}', ps[0].strip()):
                continue
            out += ps
    n = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
    out += ['NOTES: ' + re.sub(r'\n{2,}', '\n', n.strip())]
t = '\n'.join(out)
open(X + '/content.md', 'w').write(t)
h = (tag.replace('_', '_part') if '_' in tag else tag) + '_title_picture'
Image.open(f'{ROOT}/pictures/{h}.jpg').convert('RGB').save(F + '/hero.jpg', quality=92, subsampling=0)
print(tag, len(p.slides), 'slides', len(t.split()), 'words', len(os.listdir(F)), 'files')
