"""Every number of the exercise D3_1_birthday_cake that the slides and the chapter show, measured with tools/run_exercise.py.
python3 D3/D3_part1_webots_measurements.py            all runs, one after the other, writes D3_part1_webots_measurements.json
python3 D3/D3_part1_webots_measurements.py bins       only the settings whose name begins with 'bins'
Each setting runs once as it is unpacked: the random numbers for the error of the camera start from SEED = 3.
Settings in NOISE run with four other values of SEED, to see how much one run says (1,000 of them: D3_part1_exercise_many_runs.py).
Values of a run: candles, seconds, seconds of waiting for the network, failed tries, looks, tokens."""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D3/D3_part1_webots_measurements.json'
T = {'SECONDS_PER_TOKEN': '0.02'}
V = {'delivered': {}}
V |= {f'bins{b}': {'BINS': str(b)} for b in (8, 9, 15, 17, 24, 32, 64, 256)}
V |= {f'bins{b}_chunk{c}': {'BINS': str(b), 'CHUNK': str(c)} for b in (4, 8, 16) for c in (25, 10, 1)}
V |= {f'largest{l}': {'BINS': '256', 'LARGEST': f'{l}.0'} for l in (30, 60, 120)}
for c in (1, 5, 10, 25, 50):
    V[f'time_bins_chunk{c}'] = {'BINS': '256', 'CHUNK': str(c), **T}
    V[f'time_compressed_chunk{c}'] = {'OUTPUT': '"compressed"', 'CHUNK': str(c), **T}
    V[f'time_flow_chunk{c}'] = {'OUTPUT': '"flow"', 'CHUNK': str(c), **T}
for sp in (3, 6, 9):
    V |= {f'turn{sp}_chunk{c}': {'OUTPUT': '"flow"', 'CHUNK': str(c), 'CAKE_SPEED': str(sp), **T} for c in (1, 5, 10, 25, 50)}
V['turn6_use10of50'] = V['turn6_chunk50']
NOISE = ['delivered', 'bins9', 'bins15', 'bins17', 'bins24', 'bins32', 'bins256', 'bins16_chunk25', 'bins16_chunk10', 'bins16_chunk1',
         'bins4_chunk1', 'bins4_chunk10', 'largest60', 'largest120'] + [f'time_{o}_chunk{c}' for o in ('bins', 'compressed', 'flow') for c in (1, 10, 50)] + [
         f'turn6_chunk{c}' for c in (1, 5, 10, 25, 50)] + ['turn6_use10of50']


def first_ten(folder):
    """Uses only the first ten movements of each answer."""
    p, old = folder / 'controllers' / 'candles' / 'candles.py', 'party.execute(chunk, tokens)'
    t = p.read_text(encoding='utf-8')
    assert t.count(old) == 1
    p.write_text(t.replace(old, 'party.execute(chunk[:10], tokens)'), encoding='utf-8')


def run(name, seed=3):
    with Run('D3_1_birthday_cake', {**V[name], 'SEED': str(seed)}, prepare=first_ten if 'use10' in name else None) as r:
        r.wait('Tokens written|Error', 240)
        o = r.output()
    m = re.search(r'burn: (\d+) of 12, after ([\d.]+) s\. The arm waited ([\d.]+) s.*?tries: (\d+)\. Looks: (\d+)\. Tokens written: (\d+)', o, re.S)
    if not m:
        sys.exit(f'{name}: {o}')
    return [int(m[1]), float(m[2]), float(m[3]), int(m[4]), int(m[5]), int(m[6])]


if __name__ == '__main__':
    J = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for name in V:
        if sys.argv[1:] and not any(name.startswith(a) for a in sys.argv[1:]):
            continue
        for seed in (3, 1, 2, 4, 5) if name in NOISE else (3,):
            J.setdefault(name, {})[str(seed)] = r = run(name, seed)
            print(name, 'seed', seed, r, flush=True)
            json.dump(J, open(OUT, 'w'), indent=0)
