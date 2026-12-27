"""Every number of the exercise D3_2_honest_test that the slides and the chapter show, measured with tools/run_exercise.py.

    python3 D3/D3_part2_webots_measurements.py            all runs, one after the other, writes D3_part2_webots_measurements.json
    python3 D3/D3_part2_webots_measurements.py matrix     only the settings whose name begins with 'matrix'

The scenes of the exercise start from the number SCENES = 1000 (trial 0 is scene 1000, then 1001 ...). To see how much one run says,
the matrix also runs with ten other values of SCENES.
A run gives for every test: successes of A, B and C.

    python3 D3/D3_part2_webots_measurements.py pairs      100 scenes of every test: the answer of every network in every scene (error in mm, place).
                                                          All networks get the same scenes, so one counts the scenes in which exactly one of two succeeds.
    python3 D3/D3_part2_webots_measurements.py nearest    the tests "word" and "own" with the word green, 100 scenes: which block lay nearest to the place that was pressed?
"""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D3/D3_part2_webots_measurements.json'
SIX = '["standard", "moved", "word", "light", "stranger", "camera"]'
V = {'delivered': {}}
V |= {f'matrix 20, scenes {s}': {'TESTS': SIX, 'SCENES': str(s)} for s in range(1000, 12000, 1000)}
V['matrix 100, scenes 1000'] = {'TESTS': SIX, 'TRIALS': '100'}
V |= {f'stranger {n}': {'TESTS': '["stranger"]', 'TRIALS': str(n)} for n in (5, 10, 20, 100)}
V |= {f'close 8, {n} trials': {'CLOSE': '8', 'TRIALS': str(n)} for n in (20, 40, 100)}
OWN = {'light 0.1': {'OWN_LIGHT': '0.1'}, 'turn 15': {'OWN_TURN': '15'}, 'green': {'OWN_WORD': '"green"'}, 'all': {}}
V |= {f'own {k}, {n} trials': {'TESTS': '["own"]', 'TRIALS': str(n), **c} for k, c in OWN.items() for n in (20, 100)}
IDEA, NOTE = '        # your ideas (experiment 7)', 'fair.note(network, test, error < CLOSE)'
ALL = '        scene.clear()\n' + 4 * '        scene.put("%s", scene.anywhere())\n' % ('red', 'blue', 'orange', 'green') + (
    '        scene.word = scene.random.choice(["red", "blue"])\n        scene.light = scene.random.uniform(0.4, 1.3)')


def change(old, new):
    """Changes one line in the copy of the program."""

    def f(folder):
        p = folder / 'controllers' / 'buyer' / 'buyer.py'
        t = p.read_text(encoding='utf-8')
        assert t.count(old) == 1, old
        p.write_text(t.replace(old, new), encoding='utf-8')

    return f


def run(name):
    sets = V[name]
    n = int(sets.get('TRIALS', 20))
    with Run('D3_2_honest_test', sets, prepare=change(IDEA, ALL) if name.startswith('own all') else None) as r:
        r.wait('End of the report|Error', 900)
        o = r.output()
    res = {m[1]: [round(int(x) * n / 100) for x in re.findall(r'(\d+)\s+\(\d+-\d+\)', m[2])] for m in re.finditer(r'(?m)^(\w+) +((?:\d+\s+\(\d+-\d+\)\s*){3})$', o)}
    if not res:
        sys.exit(f'{name}: {o}')
    return dict(trials=n, successes=res)


def pairs():
    from math import comb

    f = change(NOTE, NOTE + "; print('PAIR', test, number, network, repr(error), round(place[0], 4), round(place[1], 4))")
    with Run('D3_2_honest_test', {'TESTS': SIX, 'TRIALS': '100'}, prepare=f) as r:
        r.wait('End of the report|Error', 900)
        o = r.output()
    E = {}
    for m in re.finditer(r'PAIR (\w+) (\d+) (\w) ([\d.e-]+) (-?[\d.]+) (-?[\d.]+)', o):
        E.setdefault(m[1], {}).setdefault(m[3], []).append([float(m[k]) for k in (4, 5, 6)])
    sign = lambda a, b: round(min(1, 2 * sum(comb(a + b, k) for k in range(max(a, b), a + b + 1)) / 2 ** (a + b)), 4) if a + b else 1
    R = {}
    for test, close in [(t, 15) for t in E] + [('standard', 8)]:
        S = {n: [e[0] < close for e in E[test][n]] for n in 'ABC'}
        R[f'{test}, {close} mm'] = {f'{a} against {b}': dict(only_first=(x := sum(u and not v for u, v in zip(S[a], S[b]))), only_second=(y := sum(v and not u for u, v in zip(S[a], S[b]))), sign_test=sign(x, y)) for a, b in ('AB', 'AC', 'BC')}
    q = {t: {n: [round(1000 * (max(v) - min(v))) for v in list(zip(*E[t][n]))[1:]] for n in 'ABC'} for t in ('standard', 'moved')}
    totals = {k: {n: sum(e[0] < c for e in E[t][n]) for n in 'ABC'} for k, t, c in [(f'{t}, 15 mm', t, 15) for t in E] + [('standard, 8 mm', 'standard', 8)]}
    for k, q_ in R.items():  # both ways of counting must agree
        for p, v in q_.items():
            assert totals[k][p[0]] - totals[k][p[-1]] == v['only_first'] - v['only_second'], (k, p)
    return dict(scenes={t: len(v['A']) for t, v in E.items()}, totals=totals, pairs=R, answers_spread_mm=q)


def nearest():
    f = change(NOTE, NOTE + "; print('NEAREST', test, network, min(scene.blocks, key=lambda c: (scene.blocks[c][0] - place[0]) ** 2 + (scene.blocks[c][1] - place[1]) ** 2))")
    with Run('D3_2_honest_test', {'TESTS': '["word", "own"]', 'OWN_WORD': '"green"', 'TRIALS': '100'}, prepare=f) as r:
        r.wait('End of the report|Error', 900)
        o = r.output()
    N = {}
    for test, network, colour in re.findall(r'NEAREST (\w+) (\w) (\w+)', o):
        q = N.setdefault('word blue' if test == 'word' else 'word green', {}).setdefault(network, {})
        q[colour] = q.get(colour, 0) + 1
    return N


if __name__ == '__main__':
    J = json.load(open(OUT)) if os.path.exists(OUT) else {}
    if sys.argv[1:] in (['pairs'], ['nearest']):
        key = 'same scenes' if sys.argv[1] == 'pairs' else 'nearest block'
        J[key] = pairs() if sys.argv[1] == 'pairs' else nearest()
        json.dump(J, open(OUT, 'w'), indent=0)
        print(json.dumps(J[key], indent=1))
        sys.exit()
    for name in V:
        if sys.argv[1:] and not any(name.startswith(a) for a in sys.argv[1:]):
            continue
        J[name] = run(name)
        print(name, J[name], flush=True)
        json.dump(J, open(OUT, 'w'), indent=0)
