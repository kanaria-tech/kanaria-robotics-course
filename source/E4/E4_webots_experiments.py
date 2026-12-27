"""Runs the exercise of lecture E4 with the settings of all experiments, Webots stays hidden.

    python3 E4/E4_webots_experiments.py            all settings, writes E4/E4_webots_results.txt and .json
    python3 E4/E4_webots_experiments.py 5 6        only these, prints them

Webots is started and stopped only by tools/run_exercise.py.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

W = dict(SEE_FROM=4.0)
C = dict(W, EYES='compressed', COMPUTER='robot computer')
X = dict(W, EYES='excellent', COMPUTER='desktop PC', BATTERY='extra')
V = {
    '0 today': {},
    '1 excellent eyes': dict(W, EYES='excellent'),
    '2 desktop PC': dict(W, EYES='excellent', COMPUTER='desktop PC'),
    '3a extra battery, small motors': X,
    '3 extra battery, strong motors': dict(X, MOTOR='strong'),
    '4 robot computer': dict(W, EYES='excellent', COMPUTER='robot computer'),
    '5 compressed': C,
    '5b compressed, strong motors': dict(C, MOTOR='strong'),
    '6 wrong calibration': dict(C, CALIBRATION='robot_08.json'),
    '7 riddle': dict(C, TROUBLE='riddle'),
    '7b riddle, 0.8 m/s': dict(C, TROUBLE='riddle', SPEED=0.8),
    '7c riddle, 1.6 m/s': dict(C, TROUBLE='riddle', SPEED=1.6),
    '8 fast': dict(C, SPEED=1.6),
    '10 excellent eyes, slower': dict(W, EYES='excellent', COMPUTER='robot computer', SPEED=1.08),
    '9 good eyes, robot computer': dict(W, EYES='good', COMPUTER='robot computer'),
}


def numbers(text):
    """the printed report as a dictionary: name -> [calculated, measured]"""
    out = {}
    for name in ('time for one trip', 'way until it stands', 'push on the ramp', 'energy for 8 hours', 'parking error'):
        rows = re.findall(rf'(?m)^{name}\s+(-?[\d.]+)\s+(-?[\d.]+|-)\s', text.split('calculated  measured')[-1])
        if rows:
            out[name] = [float(rows[0][0]), None if rows[0][1] == '-' else float(rows[0][1])]
    m = re.search(r'Reaction ([\d.]+) s, average power (\d+) W, broken budgets: (\d+)', text)
    out['reaction s'], out['power W'], out['broken'] = float(m[1]), int(m[2]), int(m[3])
    out['events'] = re.findall(r'([\d.]+) s, at\s+([\d.]+) m: (.*)', text)
    return out


if __name__ == '__main__':
    keys = [k for k in V if not sys.argv[1:] or k.split()[0] in sys.argv[1:]]
    texts, data = [], {}
    for k in keys:
        with Run('E4_one_small_wish', {'courier.py:' + n: json.dumps(v) if isinstance(v, str) else str(v) for n, v in V[k].items()}) as run:
            run.wait(r'End of the report', 120)
            text = '\n'.join(l for l in run.output().split('\n') if 'INFO' not in l)
        texts.append(f'## {k}  {V[k]}\n{text}')
        print(texts[-1], flush=True)
        data[k] = numbers(text)
    if not sys.argv[1:]:
        open(ROOT + '/E4/E4_webots_results.txt', 'w').write('\n'.join(texts) + '\n')
        json.dump(data, open(ROOT + '/E4/E4_webots_results.json', 'w'), indent=1)
