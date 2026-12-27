"""Runs every experiment of the exercise E5_which_weed in Webots and writes E5_exercise_results.json.
   python3 E5/E5_measure_exercise.py          (about two minutes; Webots stays hidden)
The exercise itself is not changed: tools/run_exercise.py works with a copy. Two lines are added to the copy, which print the
plants that were hit and the places of the liquid. The pictures of the lecture use them."""
import json, re, sys
from pathlib import Path

E5 = Path(__file__).resolve().parent
sys.path.insert(0, str(E5.parent / 'tools'))
from run_exercise import Run

L, C = {'LEAD': '0.15'}, {'LEAD': '0.15', 'CUT': '0.87'}
RUNS = {
    '0': ('bed', {}),
    '1 LEAD 0.15': ('bed', L),
    '2 CUT 0.3': ('bed', {**L, 'CUT': '0.3'}),
    '2 CUT 0.7': ('bed', {**L, 'CUT': '0.7'}),
    '2 CUT 0.87': ('bed', C),
    '2 CUT 0.95': ('bed', {**L, 'CUT': '0.95'}),
    '3 SPEED 0.25': ('bed', {**C, 'SPEED': '0.25'}),
    '3 SPEED 1.0': ('bed', {**C, 'SPEED': '1.0'}),
    '3 SPEED 2.0': ('bed', {**C, 'SPEED': '2.0'}),
    '4 NOZZLE 30': ('bed', {**C, 'NOZZLE': '30'}),
    '4 NOZZLE 5': ('bed', {**C, 'NOZZLE': '5'}),
    '5 ROWS': ('bed', {**C, 'ROWS': 'True'}),
    '5 ROWS NOZZLE 5': ('bed', {**C, 'ROWS': 'True', 'NOZZLE': '5'}),
    '6 KILL 2 CUT 0.87': ('bed', {**C, 'KILL': '2'}),
    '6 KILL 2 CUT 0.5': ('bed', {**L, 'KILL': '2'}),
    '6 KILL 2 CUT 0.17': ('bed', {**L, 'KILL': '2', 'CUT': '0.17'}),
    '7 young': ('young_bed', C),
    '7 young ROWS': ('young_bed', {**C, 'ROWS': 'True'}),
}
MORE = """
print('DEAD', ' '.join(t['n'] for t in bed.truth if t.get('dead')))
print('SPOTS', ' '.join('%.3f,%.3f,%.3f,%.3f' % s for s in bed.spots))
print('SHOTS', sum(1 for q in bed.plants if getattr(q, 'sprayed', False)), 'of', len(bed.plants))
print('END', flush=True)
"""


def prepare(folder):
    f = folder / 'controllers/weeder/weeder.py'
    f.write_text(f.read_text(encoding='utf-8') + MORE, encoding='utf-8')


def one(world, values):
    with Run('E5_which_weed', values, world=world + '.wbt', prepare=prepare) as run:
        run.wait(r'(?m)^END', 180)
        t = run.output()
    n = lambda p: [int(k) for k in re.search(p, t).groups()]
    weeds, hit, missed, doubt, unseen, beside = n(r'weeds +(\d+): (\d+) hit, (\d+) missed \((\d+) taken for lettuce, (\d+) not found alone, (\d+) shot beside\)')
    lettuces, killed, wrong, neighbour = n(r'lettuces +(\d+): (\d+) killed \((\d+) taken for weeds, (\d+) by')
    ml, sec = n(r'liquid +(\d+) ml .*?time (\d+) s')
    cost, nothing = n(r'= (\d+) cents +\(doing nothing: (\d+)')
    shots, seen = n(r'SHOTS (\d+) of (\d+)')
    return dict(world=world, values=values, weeds=weeds, missed=missed, doubt=doubt, unseen=unseen, beside=beside, lettuces=lettuces, killed=killed,
                wrong=wrong, neighbour=neighbour, ml=ml, seconds=sec, cost=cost, nothing=nothing, shots=shots, seen=seen,
                dead=re.search(r'(?m)^DEAD ?(.*)$', t)[1].split(), spots=[[float(v) for v in q.split(',')] for q in re.search(r'(?m)^SPOTS ?(.*)$', t)[1].split()])


if __name__ == '__main__':
    out = {}
    for name, (world, values) in RUNS.items():
        r = out[name] = one(world, values)
        print(f"{name:20s} missed {r['missed']:3d} ({r['doubt']} doubt, {r['unseen']} not alone, {r['beside']} beside)  killed {r['killed']:3d} ({r['wrong']} wrong, {r['neighbour']} neighbour)"
              f"  {r['ml']:3d} ml  {r['seconds']:2d} s  shots {r['shots']} of {r['seen']}  = {r['cost']} cents (nothing: {r['nothing']})", flush=True)
    (E5 / 'E5_exercise_results.json').write_text(json.dumps(out, indent=0))
