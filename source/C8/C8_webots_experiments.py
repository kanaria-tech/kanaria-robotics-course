"""Runs the exercise C8_left_or_right in a hidden Webots with the values of the experiments and writes what it prints to
C8/C8_webots_results.json. "average": what 10,000 played evenings gave (price, plus or minus, looks, alarm, asked, gave up in %),
"exact": calculated price of this rule and of the best rule for independent looks.
    .venv/bin/python C8/C8_webots_experiments.py                         all cases
    .venv/bin/python C8/C8_webots_experiments.py "99.99%" "fooled"       only these; the others stay in the file as they are"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'C8')]
from run_exercise import Run  # noqa: E402

B = {'RULE': '"best"'}
CASES = [('as delivered', {}), ('75%', {'SURE': 0.75}), ('95%', {'SURE': 0.95}), ('99%', {'SURE': 0.99}), ('99.99%', {'SURE': 0.9999}),
         ('mistake 60', {**B, 'PRICE_WRONG': 60}), ('mistake 600', B), ('mistake 6000', {**B, 'PRICE_WRONG': 6000}),
         ('dark', {**B, 'EYE': 0.60}), ('bright', {**B, 'EYE': 0.95}), ('hint 80%', {**B, 'START': 0.80}), ('hint 98%', {**B, 'START': 0.98}),
         ('dark, nobody', {**B, 'EYE': 0.55, 'PRICE_ASK': None}), ('60%, nobody', {**B, 'EYE': 0.60, 'PRICE_ASK': None}),
         ('stands still', {'SURE': 0.95, 'NEW_PLACE': False}), ('fooled', {'SURE': 0.95, 'NEW_PLACE': False, 'LUCK': 15}),
         ('my rule', {'RULE': '"mine"'}), ('my rule 60%', {'RULE': '"mine"', 'EYE': 0.60}),
         # no experiment of the panel: a rule that often looks until the end, look 200 (the best rule must know about this end)
         ('to the end', {**B, 'EYE': 0.55, 'PRICE_LOOK': 1, 'PRICE_WRONG': 60000, 'PRICE_ASK': None, 'PRICE_LEAVE': 1200})]
if __name__ == '__main__':
    wanted, file = sys.argv[1:], ROOT / 'C8/C8_webots_results.json'
    assert set(wanted) <= {name for name, _ in CASES}, 'names: ' + ', '.join(name for name, _ in CASES)
    out = json.loads(file.read_text()) if file.exists() else {}
    for name, values in CASES:
        if wanted and name not in wanted:
            continue
        with Run('C8_left_or_right', {'LUCK': 1, **values}) as run:
            run.wait(r'Calculated, without chance(.|\n)*on average, alarm on.*', 240)
            t = run.output()
        bad = re.findall(r'(?m)^.*(?:Traceback|Error|WARNING).*$', t)
        m = re.search(r'rule: ([\d.]+) s on average \(plus or minus ([\d.]+)\), ([\d.]+) looks, alarm on ([\d.]+)%, asked on ([\d.]+)%, gave up on ([\d.]+)%', t)
        c = re.search(r'chance: ([\d.]+) s with this rule, ([\d.]+) s', t)
        e = re.search(r'This evening: (.*)', t)
        out[f'{name} #{values.get("LUCK", 1)}'] = r = dict(evening=e and e[1], average=m and [float(x) for x in m.groups()], exact=c and [float(x) for x in c.groups()], errors=bad)
        print(name, r, flush=True)
    file.write_text(json.dumps(out, indent=1))
