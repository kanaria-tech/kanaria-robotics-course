"""Runs the experiments of exercise A2_1_drawing_arm in Webots, on a copy, and records the path of the pen.

    python3 A2/A2_part1_webots_experiments.py            # all runs, about 2 minutes, writes A2/A2_part1_drawing_traces.json
    python3 A2/A2_part1_webots_experiments.py fast1      # only this run

Printed for every run: the line of the exercise (largest distance between plan and pen, computed by the program and seen from outside,
at the points that have a solution), and the same distance computed here from the joint sensors with the REAL link lengths.
"""
import json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

RUNS = {
    'base': {},
    'elbow': {'ELBOW': '-1'},
    'far': {'CENTRE': '(0.30, 0.0)'},
    'fast5': {'SECONDS': '5.0'},
    'fast2': {'SECONDS': '2.0'},
    'fast1': {'SECONDS': '1.0'},
    'long': {'L1': '0.21'},
}
OUT = ROOT + '/A2/A2_part1_drawing_traces.json'
L1, L2 = 0.20, 0.15  # the real links


def record(folder):
    """The copy of the exercise also prints plan and sensors in every step. The program itself stays as it is."""
    p = folder / 'controllers/draw/draw.py'
    t = p.read_text(encoding='utf-8')
    a = '    arm.compare((x, y), hand)\n'
    assert t.count(a) == 1
    p.write_text(t.replace(a, a + '    print("TRACE", round(s, 5), round(x, 5), round(y, 5), *[round(q, 5) for q in arm.angles()], ik(x, y) is not None, flush=True)\n'), encoding='utf-8')


def hand(a, b):
    return L1 * math.cos(a) + L2 * math.cos(a + b), L1 * math.sin(a) + L2 * math.sin(a + b)


data = json.load(open(OUT)) if os.path.exists(OUT) else {}
for k in sys.argv[1:] or RUNS:
    with Run('A2_1_drawing_arm', RUNS[k], prepare=record) as run:
        run.wait('Fastest joint', 120)
        text = run.output()
    line = re.search(r'Largest.*', text)[0]
    rows = [r.split()[1:] for r in text.splitlines() if r.startswith('TRACE')]
    rows = [[float(v) for v in r[:5]] + [int(r[5] == 'True')] for r in rows if float(r[0]) > 0]
    real = [1000 * math.dist(hand(r[3], r[4]), r[1:3]) for r in rows if r[5]]
    every = [1000 * math.dist(hand(r[3], r[4]), r[1:3]) for r in rows]
    print(f'{k:6} {line} | real links: {max(real):.1f} mm, mean {sum(real) / len(real):.1f} mm, over all points {max(every):.1f} mm, {len(rows)} steps', flush=True)
    data[k] = {'line': line, 'real_max': round(max(real), 2), 'real_mean': round(sum(real) / len(real), 2), 'rows': rows}
json.dump(data, open(OUT, 'w'))
