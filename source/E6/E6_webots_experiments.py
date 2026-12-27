"""Runs the exercise E6_who_said_drive in hidden Webots: all settings of E6_exercise_without_webots.py, some days each.
    python3 E6/E6_webots_experiments.py 1 2 3 4 5     days 1 to 5 -> E6_webots_runs.json (finished runs are kept)
    python3 E6/E6_webots_experiments.py show          prints the table
away (farthest from the line) and goal (distance to the goal at the end), in cm, are only in the runs that were made after 27 December 2026, 12:00:
the older runs measured the distance to the point that the nurse was steering to, and not to the line."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../tools']
from E6_exercise_without_webots import SETTINGS, line
from run_exercise import Run

FILE = HERE + '/E6_webots_runs.json'
END = r'(Arrived|Tea is cold) after ([\d.]+) s\.  Wrong commands accepted: (\d+)\.  Good commands refused: (\d+)\.  Touches: (\d+)\.  Farthest from the line: (\d+) cm\.  Fastest: ([\d.]+) m/s\.  The cart stands (\d+) cm'


def one(name, day):
    values = {k: repr(v).replace("'", '"') for k, v in dict(SETTINGS[name], DAY=day).items()}
    with Run('E6_who_said_drive', values) as run:
        m = run.wait(END, 120)
        out = run.output()
    if not m:
        return None
    call = re.search(r'calls a person at ([\d.]+) s', out)
    cost = re.search(r'takes about (\d+) millionths', out)
    return dict(end=m[1].lower(), time=float(m[2]), wrong=int(m[3]), good=int(m[4]), touches=int(m[5]), away=int(m[6]), fastest=float(m[7]), goal=int(m[8]),
                called=float(call[1]) if call else 'never', cost=int(cost[1]))


if __name__ == '__main__':
    runs = json.load(open(FILE)) if os.path.exists(FILE) else {}
    if sys.argv[1:] != ['show']:
        todo = [(n, d) for d in map(int, sys.argv[1:]) for n in SETTINGS if str(d) not in runs.get(n, {})]
        with ThreadPoolExecutor(1) as pool:
            for (n, d), r in zip(todo, pool.map(lambda q: one(*q), todo)):
                if r:
                    runs.setdefault(n, {})[str(d)] = r
                    json.dump(runs, open(FILE, 'w'), indent=0)
                print(n, d, r, flush=True)
    for n, r in runs.items():
        print(line(n, list(r.values())))
