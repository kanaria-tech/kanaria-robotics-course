"""All other numbers of the lecture D6 that are not in D6_many_scenes.py. Writes D6_numbers.json. Runs in a second."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
WAITER = ROOT + '/webots_exercises/D6_dinner_for_two/controllers/waiter'
sys.path[:0] = [WAITER]
sys.dont_write_bytecode = True
import ast
import json
import math

import checks
import interpreter
import table

out = {}
text = lambda n: open(f'{WAITER}/programs/{n}.txt').read()

# ---- one place in two frames (D6.2)
p = (*table.NORMAL['plate 1'], 0.01)
c = table.to_camera(p)
out['plate 1'] = {'table': p, 'camera': [round(v, 3) for v in c], 'back': [round(v, 3) for v in table.to_table(c)],
                  'from the arm': round(math.hypot(c[0] - 0, c[1] - 0.25), 3), 'reach': 0.72}
print('plate 1', out['plate 1'])
out['5 mm wrong'] = {'z': round(p[2] - 5, 2), 'factor': 1000}
out['edge'] = {'x of guest 2 in the program': round(table.SEATS['plate 1'][0] + 1.05, 2), 'edge': table.EDGE_X, 'right': table.SEATS['plate 2'][0]}
print(out['edge'])

# ---- the same program, different steps (D6.1)
calls = {}
for s in table.FOUR:
    t = table.Table(s)
    log = []
    skills = {n: ((lambda f, n: lambda v: (log.append(n), f(v))[1])(f, n), k) for n, (f, k) in t.skills().items()}
    interpreter.Interpreter(skills).run(interpreter.read(text('A')))
    calls[s.short] = {'all': len(log), 'pick': log.count('pick'), 'put': log.count('put'), 'last': t.last}
out['calls of A'] = calls
print('calls of program A', calls)
tree = interpreter.read(text('A'))
level, levels = [tree], 0
while level:
    level, levels = [k for q in level for k in ast.iter_child_nodes(q)], levels + 1
out['tree of A'] = {'parts': sum(1 for _ in ast.walk(tree)), 'levels': levels, 'lines': len(text('A').splitlines())}
print(out['tree of A'])

# ---- five versions of a program that was repaired after each message (D6.5)
HEAD = 'for thing in ["plate 1", "bowl 1", "plate 2", "bowl 2"]:\n'
V = {
    1: HEAD + '    if pick(see(thing)) and put(seat(thing)):\n        say(f"{thing} is on the table.")\nsay("The table is ready.")\n',
    2: HEAD + '    if pick(to_table(see(thing))) and put(seat(thing)):\n        say(f"{thing} is on the table.")\nsay("The table is ready.")\n',
    3: HEAD + '    place = to_table(see(thing))\n    held = pick(place)\n    if thing == "bowl 1" and not held:\n        held = pick(place)\n'
       '    if held and put(seat(thing)):\n        say(f"{thing} is on the table.")\nsay("The table is ready.")\n',
    4: HEAD + '    seen = see(thing)\n    if thing == "bowl 2" and seen is None:\n        say("I cannot find bowl 2.")\n    else:\n        place = to_table(seen)\n'
       '        held = pick(place)\n        if thing == "bowl 1" and not held:\n            held = pick(place)\n        if held and put(seat(thing)):\n            say(f"{thing} is on the table.")\n'
       'say("The table is ready.")\n',
    5: text('M'),
}
vs = {}
for k, prog in V.items():
    t = interpreter.read(prog)
    known = [table.run(t, s)[0] for s in table.FOUR]
    kept = [table.run(t, s)[0] for s in table.KEPT_BACK]
    first = next(((s.name, v) for s, v in zip(table.FOUR, known) if v[0] != 'good'), None)
    vs[k] = {'known': [v[0] for v in known], 'kept': [v[0] for v in kept], 'n_known': sum(v[0] == 'good' for v in known), 'n_kept': sum(v[0] == 'good' for v in kept),
             'message': first and f'{first[0]}: {first[1][1]}', 'checks': checks.complaints(t, ['words', 'numbers', 'frames', 'answers', 'loops'])}
    print(k, vs[k])
t = interpreter.read(text('A'))
out['versions'] = vs
out['A kept back'] = sum(table.run(t, s)[0][0] == 'good' for s in table.KEPT_BACK)
print('A in the scenes kept back:', out['A kept back'])

# ---- G6: how often is a rare mistake seen in n scenes?
q = 1 - 0.99 ** 4
out['rare'] = {'p': q, 'seen': {n: 1 - (1 - q) ** n for n in (1, 4, 10, 20, 50, 75, 100)}, 'need95': math.ceil(math.log(.05) / math.log(1 - q)), 'need99': math.ceil(math.log(.01) / math.log(1 - q)),
               'none in 75: rate may be': 1 - 0.05 ** (1 / 75)}
print(out['rare'])
# ---- G7: two of three wrong, if the mistakes were independent
out['majority'] = {f: 3 * f * f - 2 * f ** 3 for f in (0.1, 0.01)}
print(out['majority'])
# ---- results of the reports as shares (D6.6), calculated again from the counted numbers
out['reports'] = {'CodeActionBench': [184 / 675, 55 / 75, 3 / 20, 13 / 38, 11 / 41], 'EmbodiedSWE': [sum((2, 3, 1, 12, 11, 0)), 28 * 6, 29 / 168],
                  'packages': 440445 / 2.23e6, 'units': 211 / 3484, 'frames': 154 / 190, 'failures together': 429 / 115.36, 'majority': [130.99 / 387.44]}
print(out['reports'])
json.dump(out, open(ROOT + '/D6/D6_numbers.json', 'w'), indent=1)
