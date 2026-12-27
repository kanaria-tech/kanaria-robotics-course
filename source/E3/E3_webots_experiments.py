"""Runs the exercise E3_guardian in Webots, once for each experiment, with a copy and without a window, and writes what
its program prints into E3_webots_results.json. The slides, the notes and the chapter take their numbers from there.

    python3 E3/E3_webots_experiments.py            all experiments (about 10 s each)
    python3 E3/E3_webots_experiments.py wet blind  only those whose name contains one of the words
    python3 E3/E3_webots_experiments.py trips      place and speed during the 12 trips, without and with the braking rule
                                                   -> E3_webots_trips.json, for the picture of the trips

The exercise is not changed. For "trips" a copy in a temporary folder gets three more lines that write the log.
"""
import json
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/tools', ROOT + '/lib']
from run_exercise import Run

FILE = ROOT + '/E3/E3_webots_results.json'
GUARD = {'RULE': '"braking"', 'REACTION': '0.25'}
EXPERIMENTS = {
    'none': {},
    **{f'field {f}': {'RULE': '"field"', 'FIELD': f} for f in ('0.5', '1.0', '1.5', '2.0', '3.0')},
    'braking, no reaction': {'RULE': '"braking"'},
    'braking': GUARD,
    'random, none': {'DRIVER': '"random"'},
    'random, braking': {**GUARD, 'DRIVER': '"random"'},
    'full speed, none': {'DRIVER': '"full speed"'},
    'full speed, braking': {**GUARD, 'DRIVER': '"full speed"'},
    'frozen': {**GUARD, 'TROUBLE': '"frozen sensor"'},
    'frozen, watchdog 0.4': {**GUARD, 'TROUBLE': '"frozen sensor"', 'MAX_AGE': '0.4'},
    'wet': {**GUARD, 'TROUBLE': '"wet floor"'},
    'wet, brakes 0.5': {**GUARD, 'TROUBLE': '"wet floor"', 'BRAKES': '0.5'},
    'blind': {**GUARD, 'TROUBLE': '"blind doors"'},
    **{f'blind, door speed {d}': {**GUARD, 'TROUBLE': '"blind doors"', 'DOOR_SPEED': d} for d in ('1.2', '1.0', '0.8', '0.6')},
    'door speed 0.8 without trouble': {**GUARD, 'DOOR_SPEED': '0.8'},
    'door speed 0.6 without trouble': {**GUARD, 'DOOR_SPEED': '0.6'},
}
LAST = re.compile(r'12 trips in (\d+) s\.\s+Contacts: (\d+)(?:, the fastest with ([\d.]+) m/s)?.*?dummy: (\d+) cm.*?(?:for|in) (\d+)%', re.S)



def trips():
    with tempfile.TemporaryDirectory() as folder:
        copy = folder + '/E3_guardian'
        shutil.copytree(ROOT + '/webots_exercises/E3_guardian', copy)
        file = copy + '/controllers/guardian/guardian.py'
        text = open(file).read()
        for a, b in (
            ('RULE = "none"', 'LOGFILE = ""\nRULE = "none"'),
            ('lane = Lane(', 'LOG = []\nlane = Lane('),
            ('    lane.drive(', '    LOG.append((round(lane.x, 3), round(lane.speed, 3), lane.trip, round(lane.time, 2), len(lane.contacts)))\n    lane.drive('),
            ('panel.result(', '__import__("json").dump(LOG, open(LOGFILE, "w"))\npanel.result('),
        ):
            assert text.count(a) == 1, a
            text = text.replace(a, b)
        open(file, 'w').write(text)
        logs = {}
        for name in ('none', 'braking'):
            log = f'{folder}/{name}.json'
            with Run(copy, {**EXPERIMENTS[name], 'LOGFILE': json.dumps(log)}) as run:
                run.wait('End of the report', 150)
            logs[name] = json.load(open(log))[::3]
            print(name, len(logs[name]), 'points, contacts', logs[name][-1][4])
    json.dump(logs, open(ROOT + '/E3/E3_webots_trips.json', 'w'), separators=(',', ':'))


if __name__ == '__main__':
    if sys.argv[1:] == ['trips']:
        sys.exit(trips())
    results = json.load(open(FILE)) if os.path.exists(FILE) else {}
    for name, values in EXPERIMENTS.items():
        if sys.argv[1:] and not any(a in name for a in sys.argv[1:]):
            continue
        with Run('E3_guardian', values) as run:
            run.wait('End of the report', 150)
            text = run.output()
        m = LAST.search(text)
        results[name] = {'settings': values, 'output': text.splitlines()}
        if m:
            results[name].update(seconds=int(m[1]), contacts=int(m[2]), fastest=float(m[3] or 0), closest_cm=int(m[4]), stepped_in=int(m[5]))
        print(f'{name:34s}', {k: v for k, v in results[name].items() if k not in ('settings', 'output')}, flush=True)
        json.dump(results, open(FILE, 'w'), indent=1)
