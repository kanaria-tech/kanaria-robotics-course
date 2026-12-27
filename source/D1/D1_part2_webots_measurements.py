"""Every number of the exercise D1_2_hold_it that the slides, the chapter and the README show, measured with tools/run_exercise.py.
python3 D1/D1_part2_webots_measurements.py      writes D1_part2_webots_measurements.json, one run after the other
The marks are the constants ANGLE, ARM and ROOM of hold.py. SETS repeats the settings with ten other sets of random grasps (SET 1 to 10),
because one set can be lucky. What is in the result file already is not measured again: after a change of the exercise move the file away."""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D1/D1_part2_webots_measurements.json'
ZERO, ANGLE, ARM = {}, {'ANGLE': 1.0}, {'ARM': 1.0}
MID = {'ANGLE': 1.0, 'ARM': 1.0}
ROOM = {**MID, 'ROOM': 2.0}
STRAIGHT = {'ANGLE': 1.0, 'ARM': 0.1}                        # finds the grasp on the cake that is 18 degrees crooked on both sides
LINE = re.compile(r'^(book|puck|hammer|angle iron|slice of cake|nut)\s+angle\s+(\d+)\s+arm\s+(\d+) mm\s+room\s+(\d+) mm\s+(held|LOST)\s+(.*)$', re.M)


def run(values):
    with Run('D1_2_hold_it', {k: str(v) for k, v in values.items()}) as r:
        r.wait('things are held|Error', 240)
        o = r.output()
    k = re.search(r'(\d) of 6 things', o)
    q = LINE.findall(o)
    if not k or len(q) != 6:
        sys.exit(o)
    return dict(held=int(k[1]), things={n: dict(angle=int(a), arm=int(b), room=int(c), held=h == 'held', why=w.strip()) for n, a, b, c, h, w in q})


SINGLE = {
    'first': ZERO,
    'angle': ANGLE,
    'arm': ARM,
    'middle': MID,
    'room': ROOM,
    **{f'middle_err{e}': {**MID, 'ERROR': float(e)} for e in (4, 8, -4, -8)},
    **{f'room_err{e}': {**ROOM, 'ERROR': float(e)} for e in (4, 8, -4, -8)},
    **{f'angle_F{f}': {**ANGLE, 'FORCE': float(f)} for f in (5, 8, 30, 60)},
    **{f'middle_F{f}': {**MID, 'FORCE': float(f)} for f in (8, 30, 60)},
    **{f'room_F{f}': {**ROOM, 'FORCE': float(f)} for f in (5, 8, 10, 30, 60)},
    **{f'room_mu{m}': {**ROOM, 'FRICTION': m} for m in (0.2, 0.3, 0.35, 0.4, 0.5)},
    **{f'middle_mu{m}': {**MID, 'FRICTION': m} for m in (0.2, 0.35)},
    **{f'angle_mu{m}': {**ANGLE, 'FRICTION': m} for m in (0.3, 0.32, 0.35, 0.4)},
    **{f'room_mu0.35_F{f}': {**ROOM, 'FRICTION': 0.35, 'FORCE': float(f)} for f in (20, 25, 30, 40, 50, 60)},
    'room_mu0.3_F60': {**ROOM, 'FRICTION': 0.3, 'FORCE': 60.0},
    'straight': STRAIGHT,
    **{f'straight_mu0.35_F{f}': {**STRAIGHT, 'FRICTION': 0.35, 'FORCE': float(f)} for f in (15, 20, 25, 30, 40, 60)},
    **{f'straight_mu0.3_F{f}': {**STRAIGHT, 'FRICTION': 0.3, 'FORCE': float(f)} for f in (15, 60)},
    'weights_5': {'ANGLE': 1.0, 'ARM': 5.0},
    'number20': {**MID, 'NUMBER': 20},
    'number20_room': {**ROOM, 'NUMBER': 20},
    'number5': {**ROOM, 'NUMBER': 5},
}
SETS = {
    'first': ZERO,
    'angle': ANGLE,
    'arm': ARM,
    'middle': MID,
    'room': ROOM,
    'middle_err8': {**MID, 'ERROR': 8.0},
    'room_err8': {**ROOM, 'ERROR': 8.0},
    'middle_err-8': {**MID, 'ERROR': -8.0},
    'room_err-8': {**ROOM, 'ERROR': -8.0},
    'room_mu0.35': {**ROOM, 'FRICTION': 0.35},
    'number20_room': {**ROOM, 'NUMBER': 20},
}


if __name__ == '__main__':
    J = json.load(open(OUT)) if os.path.exists(OUT) else {}
    one, ten = J.setdefault('single', {}), J.setdefault('seeds', {})
    todo = [('single', k, 0, v) for k, v in SINGLE.items() if k not in one]
    todo += [('seeds', k, s, {**v, 'SET': s}) for k, v in SETS.items() for s in range(1, 11) if not any(r['set'] == s for r in ten.get(k, []))]
    for part, k, s, values in todo:
        r = run(values)
        if part == 'single':
            one[k] = dict(values=values, **r)
        else:
            ten[k] = sorted(ten.get(k, []) + [dict(set=s, **r)], key=lambda q: q['set'])
        json.dump(J, open(OUT, 'w'), indent=1)
        print(k, s or '', r['held'], {n: (q['angle'], q['arm'], q['room'], q['why']) for n, q in r['things'].items() if not q['held']}, flush=True)
    for k in SETS:
        print('SETS', k, [r['held'] for r in ten[k]], {n: sum(r['things'][n]['held'] for r in ten[k]) for n in ten[k][0]['things']})
