"""Writes the text of finished decks, slide by slide with notes, picture names and links, for reading and audits.

    .venv/bin/python tools/deck_text.py decks/A2_1_Where_Is_the_Hand.pptx [more]   ->  ../work/decktext/A2_1.txt"""

import re
import sys
from pathlib import Path

from pptx import Presentation

out = Path(__file__).resolve().parents[2] / 'work/decktext'
out.mkdir(parents=True, exist_ok=True)
for f in sys.argv[1:]:
    lines = []
    for no, slide in enumerate(Presentation(f).slides, 1):
        title = next((s.text_frame.text for s in slide.placeholders if 'TITLE' in str(s.placeholder_format.type)), '')
        lines.append(f'\n===== slide {no}: {title}')
        for sh in slide.shapes:
            if sh._element.tag.endswith('}pic'):
                lines.append('[picture] ' + (sh._element.nvPicPr.cNvPr.get('descr') or 'NO ALTERNATIVE TEXT'))
            elif getattr(sh, 'has_table', False) and sh.has_table:
                lines += [' | '.join(c.text for c in r.cells) for r in sh.table.rows]
            elif getattr(sh, 'has_chart', False) and sh.has_chart:
                lines.append('[chart] ' + (sh._element.nvGraphicFramePr.cNvPr.get('descr') or sh.name))
            elif sh.has_text_frame and sh.text_frame.text.strip() and sh.text_frame.text != title:
                lines.append(sh.text_frame.text)
        if slide.has_notes_slide:
            lines.append('--- notes\n' + slide.notes_slide.notes_text_frame.text)
    code = re.match(r'[A-E]\d(_\d)?', Path(f).name)[0]
    (out / (code + '.txt')).write_text('\n'.join(lines))
    print(out / (code + '.txt'), len(' '.join(lines).split()), 'words')
