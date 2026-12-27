"""Runs the experiments of the exercise B2_1_around_the_post and prints the results used in deck B2_1 (slide "What the exercise shows").
Webots is started and stopped only by tools/run_exercise.py (hidden, a copy of the exercise, at most three at once).
python3 B2/B2_part1_webots_experiments.py            all of them -> B2_part1_webots_results.json
python3 B2/B2_part1_webots_experiments.py via120 pl0 only these"""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2', ROOT + '/tools']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from run_exercise import Run

PL = {'ROUTE': '"planner"'}
V = {
    '0': {},
    'right': {'ELBOW': '"right"'},
    'via100': {'ROUTE': '"via"', 'VIA': '(36, -100)'},
    'via120': {'ROUTE': '"via"', 'VIA': '(36, -120)'},
    'via140': {'ROUTE': '"via"', 'VIA': '(36, -140)'},
    'pl0': {**PL, 'MARGIN': '0.0'},
    'pl2': PL,
    'pl3': {**PL, 'MARGIN': '0.03'},
    'pl4': {**PL, 'MARGIN': '0.04'},
    'pl5': {**PL, 'MARGIN': '0.05'},
    'fast': {**PL, 'SPEED': '360'},
    'slow': {**PL, 'SPEED': '60'},
    'wait10': {**PL, 'WAIT': '0.10'},
    'wait18': {**PL, 'WAIT': '0.18'},
    'cam3': {**PL, 'CAMERA_ERROR': '0.003'},
    'cam5': {**PL, 'CAMERA_ERROR': '0.005'},
    'cam10': {**PL, 'CAMERA_ERROR': '0.010'},
    'cam5other': {**PL, 'CAMERA_ERROR': '0.005', 'SEED': '1'},
    'cam10other': {**PL, 'CAMERA_ERROR': '0.010', 'SEED': '1'},
    'moved120': {'ROUTE': '"via"', 'VIA': '(36, -120)', 'POST': '(0.38, 0.10)'},
    'moved140': {'ROUTE': '"via"', 'VIA': '(36, -140)', 'POST': '(0.38, 0.10)'},
    'moved_pl': {**PL, 'POST': '(0.38, 0.10)'},
    'best': {**PL, 'MARGIN': '0.0', 'SPEED': '360', 'WAIT': '0.18'},
    'best2': {**PL, 'SPEED': '360', 'WAIT': '0.18'},
    'corner': {**PL, 'MARGIN': '0.0', 'SPEED': '360', 'POST': '(0.38, 0.10)'},  # the test between two steps must go over the corners of the path
}
FILE = ROOT + '/B2/B2_part1_webots_results.json'
res = json.load(open(FILE)) if os.path.exists(FILE) else {}
for k in sys.argv[1:] or V:
    with Run('B2_1_around_the_post', V[k]) as run:
        found = run.wait('Time per part|not move at all', 120)
        lines = [l for l in run.output().splitlines() if l.startswith(('Deliv', 'Time', 'Trace', '  File', 'The ')) or 'rror' in l]
    res[k] = dict(values=V[k], output=lines, finished=bool(found))
    print('##', k, V[k], '' if found else 'NOT FINISHED')
    print('\n'.join(lines), flush=True)
    json.dump(res, open(FILE, 'w'), indent=1)
