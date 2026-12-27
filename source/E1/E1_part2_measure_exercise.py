"""Runs the exercise E1_2_small_warehouse in a hidden Webots (tools/run_exercise.py, on COPIES) and compares every report with the
same program without Webots (E1_part2_warehouse_many_starts.py). ORDERS = 4 is the exercise as it is delivered.
    python3 E1/E1_part2_measure_exercise.py          about ten minutes -> E1_part2_exercise_measured.json"""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'tools'), str(HERE)]
from run_exercise import Run  # noqa: E402

BID = '    return steps(robot.free_at, box.shelf)\n'
FREE = '    return robot.free_in + steps(robot.free_at, box.shelf)\n'
AGED = '    return robot.free_in + steps(robot.free_at, box.shelf) - 0.1 * box.age\n'
B = '"booked"'
S = {'1 as delivered': {}, '2 signs': dict(ONE_WAY=True), '3 booked': dict(PATHS=B),
     '4 16 signs': dict(ROBOTS=16, ONE_WAY=True), '4 16 booked': dict(ROBOTS=16, PATHS=B), '4 16 both': dict(ROBOTS=16, PATHS=B, ONE_WAY=True)}
S |= {f'5 {n} booked': dict(ROBOTS=n, PATHS=B) for n in (1, 4, 12, 24)}
S |= {f'6 {j}': dict(JOBS=f'"{j}"', PATHS=B) for j in ('turn', 'nearest', 'best')}
S |= {'7 delivered': dict(JOBS='"auction"', PATHS=B), '7 free': dict(JOBS='"auction"', PATHS=B, bid=FREE), '7 aged': dict(JOBS='"auction"', PATHS=B, bid=AGED)}
S |= {'8 old 8': dict(ONE_WAY='"old"'), '8 old 8 orders 9': dict(ONE_WAY='"old"', ORDERS=9), '8 old 16': dict(ONE_WAY='"old"', ROBOTS=16)}
S |= {'8 complete 8 orders 9': dict(ONE_WAY=True, ORDERS=9)}


def one(name):
    s = dict(S[name])
    bid = s.pop('bid', None)

    def change(folder):
        if bid:
            p = folder / 'controllers/fleet/fleet.py'
            t = p.read_text(encoding='utf-8')
            assert t.count(BID) == 1
            p.write_text(t.replace(BID, bid), encoding='utf-8')

    with Run('E1_2_small_warehouse', {k: str(v) for k, v in s.items()}, prepare=change) as run:
        run.wait('End of the report', 400)
        t = run.output()
    f = lambda q: (lambda m: float(m[1]) if m else None)(re.search(q, t))
    return name, dict(boxes=f(r'Boxes delivered +(\d+)'), driven=f(r'for each box +([\d.]+)'), mean=f(r'order to table +(\d+)'), wait=f(r'longest (\d+)'), open=f(r'still open +(\d+)'), stuck=f(r'since step (\d+)'))


if __name__ == '__main__':
    from E1_part2_warehouse_many_starts import run

    SIGNS = {'False': False, 'True': 'full', 'old': True}      # the names in E1_part2_warehouse_many_starts.py
    d = {}
    with ThreadPoolExecutor(2) as pool:
        for name, z in pool.map(one, S):
            s = S[name]
            g = lambda k, x: str(s.get(k, x)).strip('"')
            b = {FREE: 'free', AGED: 'aged'}.get(s.get('bid'), 'near')
            p = run(int(g('ROBOTS', 8)), g('JOBS', 'nearest'), g('PATHS', 'blind'), SIGNS[g('ONE_WAY', False)], b, s.get('ORDERS', 4))
            same = z['boxes'] == p['boxes'] and z['stuck'] == p['stuck'] and z['wait'] == p['wait'] and z['open'] == p['open']
            d[name] = dict(webots=z, same_as_program=same)
            print(f'{name:22s}', z, 'the same as without Webots' if same else f'DIFFERENT {p}', flush=True)
            (HERE / 'E1_part2_exercise_measured.json').write_text(json.dumps(d, indent=1))
