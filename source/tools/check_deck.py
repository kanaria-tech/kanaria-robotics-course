"""Checks finished decks against docs/STYLE.md.

    .venv/bin/python tools/check_deck.py decks/A2_1_Where_Is_the_Hand.pptx [more decks]   [--all: also list soft hints]

Hard findings: text that does not fit its box, shapes outside the slide, small fonts, empty alternative texts, forgotten markup,
missing notes, missing parts (words, sources, Go deeper), too many words. Hints: phrases that sound like AI text."""

import re
import sys
from functools import lru_cache
from pathlib import Path

from PIL import ImageFont
from pptx import Presentation
from pptx.util import Emu

FONT = {}
for style, names in {'r': ['Carlito-Regular.ttf'], 'b': ['Carlito-Bold.ttf']}.items():
    for folder in (Path.home() / 'Library/Fonts', Path('/Library/Fonts'), Path('/usr/share/fonts/truetype/crosextra')):
        for n in names:
            if (folder / n).exists():
                FONT[style] = str(folder / n)
if len(FONT) < 2:
    sys.exit('The font Carlito is missing: brew install --cask font-carlito')
HABITS = {
    r'\bnobody\b': 'nobody',
    r'[Tt]he (lesson|trick|price|remedy|cure|reward|catch|moral|punchline)\b': 'the lesson/trick/price',
    r'\bhonest(ly)?\b': 'honest',
    r'\b(simply|surprising(ly)?|quietly|of course|actually|beautiful(ly)?)\b': 'filler',
    r'\b[Tt]hat is (all|it|the whole \w+)\b': 'that is all',
    r"\b(is|are) not (a |an |the )?[\w ]{2,30}\. (It|They) (is|are)\b": 'is not X. It is Y',
    r', not (a|an|the) \w+\.': ', not a X.',
    r'\b(under the hood|free lunch|elephant in the room|holy grail|game.changer|magic)\b': 'idiom',
    r'[—]': 'em dash',
}
SKIP = ('Slide Number', 'Go deeper', 'Back to slide', 'Topic number', 'Go deeper label')


@lru_cache(None)
def font(style, size):
    return ImageFont.truetype(FONT[style], round(size * 10))


def width(text, style, size):
    return font(style, size).getlength(text) / 10  # points


def paragraph_lines(par, box_w, base):
    """number of lines and largest font size of one paragraph"""
    words, big = [], 0
    for run in par.runs:
        size = run.font.size.pt if run.font.size else base
        big = max(big, size)
        style = 'b' if run.font.bold else 'r'
        for w in re.findall(r'\S+\s*|\s+', run.text):
            words.append((w, style, size))
    lines, x = 1, 0.0
    for w, style, size in words:
        d = width(w.rstrip(), style, size)
        if x + d > box_w + 0.5 and x > 0:
            lines, x = lines + 1, 0.0
        x += width(w, style, size)
    return lines, big or base


def check(path, soft):
    prs = Presentation(path)
    W, H = prs.slide_width, prs.slide_height
    hard, hints, counts, titles = [], [], [], []
    for no, slide in enumerate(prs.slides, 1):
        title = next((s.text_frame.text for s in slide.placeholders if 'TITLE' in str(s.placeholder_format.type)), '')
        titles.append(title)
        text, code = [], []
        for sh in slide.shapes:
            if any(sh.name.startswith(k) for k in SKIP) or sh.name.startswith('Slide Number'):
                continue
            if sh.left is not None and sh.width is not None and (sh.left < -9144 or sh.top < -9144 or sh.left + sh.width > W + 20000 or sh.top + sh.height > H + 20000):
                hard.append(f'slide {no}: "{sh.name}" reaches outside the slide')
            if sh.shape_type == 13 or sh._element.tag.endswith('}pic'):
                if not sh._element.nvPicPr.cNvPr.get('descr'):
                    hard.append(f'slide {no}: picture "{sh.name}" has no alternative text')
            if sh.has_text_frame and sh.text_frame.text.strip():
                tf = sh.text_frame
                (code if sh.name == 'Code' else text).append(tf.text)
                if sh.is_placeholder:
                    ph = next((p for p in slide.slide_layout.placeholders if p.placeholder_format.idx == sh.placeholder_format.idx), None)
                    base = 16
                    w, h = (sh.width or (ph.width if ph else 0)), (sh.height or (ph.height if ph else 0))
                    if ph is not None:
                        m = re.search(r'sz="(\d+)"', ph._element.xml)
                        base = int(m[1]) / 100 if m else base
                        after = 8 if 'body' in ph.name.lower() else 0
                    else:
                        after = 0
                else:
                    w, h, base, after = sh.width, sh.height, 18, 0
                need = 0
                for par in tf.paragraphs:
                    if not par.runs:
                        need += base * 1.2
                        continue
                    indent = 14 if 'buChar' in par._p.xml else 0
                    lines, size = paragraph_lines(par, Emu(w).pt - indent - Emu(tf.margin_left + tf.margin_right).pt, base)
                    space = par.space_after.pt if par.space_after is not None and hasattr(par.space_after, 'pt') else after
                    need += lines * size * 1.21 + space
                    for run in par.runs:
                        if run.font.size and run.font.size.pt < 10.4 and run.text.strip():
                            hard.append(f'slide {no}: {run.font.size.pt} pt text: "{run.text[:40]}"')
                need -= after
                if h and need > Emu(h).pt * 1.04 + 3:
                    hard.append(f'slide {no}: text needs {need / 72:.2f} in, box "{sh.name}" has {Emu(h).inches:.2f} in: "{tf.text[:50]}"')
            if sh.has_table if hasattr(sh, 'has_table') else False:
                rows = [[c.text for c in r.cells] for r in sh.table.rows]
                text += [c for r in rows for c in r]
                if len(rows) > 9:
                    hints.append(f'slide {no}: table with {len(rows)} rows')
        joined = '\n'.join(text)
        n = len(re.findall(r"[^\W\d_][\w’'\-]*", joined))  # words with letters; numbers alone do not count
        counts.append(n)
        last = title.startswith(('Sources', 'Words of this lecture', 'Where today sits'))
        if n > 130 and not last:
            hard.append(f'slide {no}: {n} words (limit 130): {title}')
        for m in re.findall(r'\*\*|\[\[|\]\]|undefined|NaN|TODO|lorem', joined):
            hard.append(f'slide {no}: forgotten markup {m}')
        for rx, name in HABITS.items():
            for m in re.finditer(rx, joined):
                hints.append(f'slide {no}: {name}: "...{joined[max(0, m.start() - 30):m.end() + 25]}..."'.replace('\n', ' '))
        if not (slide.has_notes_slide and len(slide.notes_slide.notes_text_frame.text) > 20):
            hard.append(f'slide {no}: no notes')
    for part in ('Words of this lecture', 'Sources', 'Go deeper'):
        if not any(t.startswith(part) for t in titles):
            hard.append(f'the deck has no "{part}" slide')
    srt = sorted(counts)
    print(f'== {Path(path).name}: {len(counts)} slides, words per slide: median {srt[len(srt) // 2]}, largest {srt[-1]}, over 110: {sum(c > 110 for c in counts)}')
    for f in hard:
        print('  !', f)
    print(f'  {len(hard)} hard findings, {len(hints)} hints')
    if soft:
        for f in hints:
            print('  ?', f)
    return len(hard)


if __name__ == '__main__':
    files = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not files:
        sys.exit(__doc__)
    sys.exit(min(1, sum(check(f, '--all' in sys.argv) for f in files)))
