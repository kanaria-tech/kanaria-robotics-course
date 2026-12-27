"""Exercise D4_2_sign_reader in Webots, every number of the slides again, with tools/run_exercise.py (hidden Webots, a copy of the exercise).

    .venv/bin/python D4/D4_part2_webots_variants.py            all settings of the README, and A to D at 0.5, 1.5 and 2 m/s (20 runs)
    .venv/bin/python D4/D4_part2_webots_variants.py luck       all of them with four other starting places, with one at 0.5 m/s (64 runs)

    .venv/bin/python D4/D4_part2_webots_variants.py check      after a change of the program: repeats ten of the 84 runs and compares every number with the file

Result: D4/D4_part2_webots_variants.json. 'program' in this file is the fingerprint of the files that decide the result. If they are changed, also if only a comment
is new, the numbers belong to another version. Then 'check' repeats ten runs. Only if all ten are identical it writes the new fingerprint and what was compared;
otherwise move the file away and measure everything again. The exercise itself is not changed. The noise of the camera comes from fixed random numbers, so every
run with the same values gives the same result. For 'luck' the cart starts 8, 16, 24 and 32 cm further back (START), so that the camera takes its pictures at other
places. In 0.45 s, the time for one picture with a wide picture on the memory card, the cart drives 45 cm."""

import hashlib, json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from run_exercise import Run

NAME, OUT = 'D4_2_sign_reader', ROOT / 'D4' / 'D4_part2_webots_variants.json'
NEW = dict(QUEUE='"newest"')
BIN = dict(NEW, NETWORK='"binary"')
TXT = dict(BIN, LOG='"text"')
SML = dict(TXT, PICTURE=80)
S = {
    '1 delivered': {},
    '2 newest': NEW,
    '3 int8': dict(NEW, NETWORK='"int8"'),
    '3 binary': BIN,
    '4 text': TXT,
    '5 small': SML,
    '4 nothing': dict(BIN, LOG='"nothing"'),
    '6 all': dict(NETWORK='"binary"', LOG='"text"'),
}
for v in (0.5, 1.5, 2.0):
    for k in ('2 newest', '3 binary', '4 text', '5 small'):
        S[f'{k} speed {v}'] = dict(S[k], SPEED=v)
MAIN = [k for k in S if k in ('1 delivered', '2 newest', '3 int8', '3 binary', '4 text', '5 small', '6 all')]
LUCK = {f'{k} back {b}': dict(S[k], START=b) for b in (8, 16, 24, 32) for k in MAIN}
LUCK |= {f'{k} back {b}': dict(v, START=b) for b in (8, 16, 24, 32) for k, v in S.items() if ' speed ' in k and (b == 16 or 'speed 0.5' not in k)}


def program():
    folder = ROOT / 'webots_exercises' / NAME
    files = [folder / 'worlds/sign_reader.wbt', *sorted((folder / 'worlds/textures').glob('sign_*.png'), key=lambda p: p.name)]
    files += [folder / 'controllers/sign_reader' / f for f in ('sign_reader.py', 'tools.py', 'networks.py', 'float_network.bin', 'int8_network.bin', 'binary_network.bin')]
    return hashlib.sha1(b''.join(f.read_bytes() for f in files)).hexdigest()


CHECK = ['1 delivered', '2 newest', '3 int8', '3 binary', '4 text', '5 small', '6 all', '2 newest back 24', '3 binary speed 1.5 back 8', '5 small speed 2.0 back 32']


def check(J):
    """the same ten runs again; the times on this computer ('here') may be different, everything else must be identical"""
    before, same = program(), []
    for k in CHECK:
        r = one((k, (S | LUCK)[k]))[1]
        old = {a: b for a, b in J[k].items() if a != 'here'}
        same.append({a: b for a, b in r.items() if a != 'here'} == old)
        print(k, 'identical' if same[-1] else f'DIFFERENT: {r} instead of {J[k]}', flush=True)
    if not all(same) or program() != before:
        sys.exit('Not identical. The numbers do not belong to this version of the program: measure again.')
    J['checked'] = dict(date=time.strftime('%d %B %Y'), runs=CHECK, result='identical', measured_with=J['checked']['measured_with'] if 'checked' in J else J['program'])
    J['program'] = before
    OUT.write_text(json.dumps(J, indent=1))


def one(item):
    name, v = item
    with Run(NAME, {k: str(x) for k, x in v.items()}) as run:
        ok = run.wait('End of the report', 240)
        t = run.output()
    if not ok:
        return name, dict(error=t[-400:])
    o = dict(v)
    o['ms'] = float(re.search(r'together\s+([\d.]+) ms', t)[1])
    o['stages'] = {m[0].strip(): float(m[1]) for m in re.findall(r'(?m)^(camera|find sign|network|write log|steer)\s+([\d.]+) ms', t)}
    o['here'] = {m[0].strip(): float(m[1]) for m in re.findall(r'(?m)^(find sign|network)\s.*%\s+([\d.]+) ms', t)}
    m = re.search(r'Pictures taken: (\d+), answers: (\d+)', t)
    o['taken'], o['used'] = int(m[1]), int(m[2])
    m = re.search(r'comes: (\d+) ms on average, (\d+) ms at worst', t)
    o['age'], o['oldest'] = int(m[1]), int(m[2])
    g = re.search(r'Walls: (.*?)\s+(\d+) of 10', t)
    o['walls'], o['ok'] = g[1], int(g[2])
    return name, o


if __name__ == '__main__':
    todo = LUCK if 'luck' in sys.argv[1:] else S
    J = json.loads(OUT.read_text()) if OUT.exists() else {}
    if 'check' in sys.argv[1:]:
        sys.exit(check(J))
    if J.setdefault('program', program()) != program():
        sys.exit('The numbers in the file come from another version of the program. Run this program with the word check, or move the file away and measure again.')
    todo = {k: v for k, v in todo.items() if k not in J or 'error' in J[k]}
    with ThreadPoolExecutor(1) as pool:
        for k, r in pool.map(one, todo.items()):
            J[k] = r
            OUT.write_text(json.dumps(J, indent=1))
            print(k, r, flush=True)
