"""Runs all experiments of the exercise B2_2_wipe_the_glass hidden and saves what it prints, and the numbers with three
decimal places -> B2_part2_webots_results.json
Run: python3 B2/B2_part2_webots_measure.py [name ...]"""

import json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

OUT = ROOT + '/B2/B2_part2_webots_results.json'
F = '"force"'
CASES = {
    'delivered': {},
    'push0': dict(PUSH=0),
    'k2000_p8': dict(STIFFNESS=2000, PUSH=8),
    'k500_p30': dict(STIFFNESS=500, PUSH=30),
    'k500_p2': dict(STIFFNESS=500, PUSH=2),
    'force15': dict(MODE=F),
    'force40': dict(MODE=F, FORCE=40),
    'force_fast': dict(MODE=F, SPEED=0.5),
    'force_fast_d20': dict(MODE=F, SPEED=0.5, DAMPING=20),
    'force_fast_d20_edge': dict(MODE=F, SPEED=0.5, DAMPING=20, END=0.86),
    'force_edge': dict(MODE=F, END=0.86),
    'force_edge_d10': dict(MODE=F, END=0.86, DAMPING=10),
    'spring_edge': dict(STIFFNESS=500, PUSH=30, END=0.86),
    'border': dict(MODE=F, END=0.86),  # number 9 in the panel: with the two lines of border()
    'border_d10': dict(MODE=F, END=0.86, DAMPING=10),
}


def border(copy):
    """Writes the solution of number 9 into the copy of the exercise."""
    file = copy / 'controllers/wipe/wipe.py'
    text, first = file.read_text(), '    if MODE == "force":\n'
    assert text.count(first) == 1
    file.write_text(text.replace(first, '    if height < -0.010:\n        return -DAMPING * speed\n' + first))


R = json.load(open(OUT)) if os.path.exists(OUT) else {}
for k in sys.argv[1:] or CASES:
    with Run('B2_2_wipe_the_glass', {a: str(b) for a, b in CASES[k].items()}, prepare=border if k.startswith('border') else None) as run:
        run.wait(r'Finished', 120)
        time.sleep(0.3)
        t = run.output()
        numbers = json.loads((run.copy / 'panel_results.json').read_text())['runs'][-1]['results']
    R[k] = dict(says=[q for q in t.splitlines() if q.strip() and 'Control panel' not in q and 'Starting controller' not in q],
                numbers={a: round(b, 3) if isinstance(b, float) else b for a, b in numbers.items()})
    print('──', k, CASES[k])
    print('\n'.join(R[k]['says']), '\n', R[k]['numbers'], flush=True)
    json.dump(R, open(OUT, 'w'), indent=1)
