"""Tests the seven sheets of the exercise in a browser without a window: fill in, add a line, save a copy, open the copy, print.

Run in source/:  python3 E8/E8_test_sheets.py [--pictures folder]
"""
import base64
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from test_panels import Chrome                                      # noqa: E402

out = Path(tempfile.mkdtemp(prefix='sheets_', dir=HERE.parent.parent / 'work' / 'tmp' / 'E8'))
FIELDS = "[...document.querySelectorAll('input,textarea')]"
with Chrome() as chrome:
    for f in sorted((HERE.parent / 'webots_exercises' / 'E8_build_before_you_buy' / 'sheets').glob('*.html')):
        tab = chrome.tab(f.as_uri())
        tab.size(1000, 1300)
        tab.wait("document.readyState === 'complete'")
        before = tab.js(FIELDS + '.length')
        lines = tab.js("[...document.querySelectorAll('button')].filter(b => (b.getAttribute('onclick') || '').startsWith('more')).map(b => b.click()).length")
        after = tab.js(FIELDS + '.length')
        assert lines == 0 or after > before, f'{f.name}: no new line'
        nameless = tab.js(FIELDS + ".filter(e => !e.getAttribute('aria-label') && !e.closest('label')).length")
        tab.js(FIELDS + """.forEach((e, i) => { if (e.type === 'checkbox') e.checked = i % 2 === 0; else if (e.type === 'number') e.value = i % 7 + 1; else if (e.type === 'date') e.value = '2027-01-15';
            else e.value = 'ü <b> ' + i; e.dispatchEvent(new Event('input', {bubbles: true})); })""")
        values = tab.js(FIELDS + ".map(e => e.type === 'checkbox' ? e.checked : e.value)")
        shown = tab.js("getComputedStyle(document.querySelector('.ex') || document.body).display")
        tab.js("window.kept = null; URL.createObjectURL = b => { b.text().then(t => { window.kept = t; }); return 'blob:none'; }; HTMLAnchorElement.prototype.click = function () { window.keptName = this.download; }; save()")
        tab.wait('window.kept', 5)
        copy = out / tab.js('window.keptName')
        copy.write_text(tab.js('window.kept'))
        again = chrome.tab(copy.as_uri())
        again.wait("document.readyState === 'complete'")
        got = again.js(FIELDS + ".map(e => e.type === 'checkbox' ? e.checked : e.value)")
        assert got == values, f'{f.name}: values lost: {[(a, b) for a, b in zip(values, got) if a != b][:3]}'
        again.js('example()')
        pdf = base64.b64decode(again.call('Page.printToPDF', {'preferCSSPageSize': True, 'printBackground': True})['data'])
        (out / (f.stem + '.pdf')).write_bytes(pdf)
        pages = len(re.findall(rb'/Type\s*/Page[^s]', pdf))
        if f.name.startswith('6_'):                              # nine good runs in lines 1 to 10, one more good run in line 11: only the first ten count
            got = tab.js("(() => { document.querySelectorAll('.good').forEach((e, i) => { e.checked = i < 9 || i === 10; }); document.getElementById('n').value = 10; sums(); return document.getElementById('shows').textContent; })()")
            assert got.startswith('9 of 10') and 'at least 60%' in got, got
            print('   ', got)
            for typed, says in (('10', '10 of 10 runs'), ('1e1', '10 of 10 runs'), ('0', 'No run yet'), ('-1', 'Please write'), ('21', 'Please write'), ('2.5', 'Please write'), ('', '')):
                got = tab.js("(() => { document.querySelectorAll('.good').forEach(e => { e.checked = true; }); document.getElementById('n').value = '" + typed + "'; sums(); return document.getElementById('shows').textContent; })()")
                assert got.startswith(says) and (says or not got) and ('74%' in got) == (typed in ('10', '1e1')), (typed, got)
            print('    impossible numbers of runs get a message and no result')
        bad = tab.errors + again.errors + [u for u in tab.outside + again.outside if not u.startswith('file:')]
        assert not bad, f'{f.name}: {bad}'
        text = tab.js("document.getElementById('total') ? document.getElementById('total').textContent : ''")
        print(f'{f.name:34} {after} fields, {lines} buttons for more lines, {nameless} fields without a name, {pages} pages, copy: all values kept', text)
print('All sheets passed. Copies in', out)
