"""Runs the seven experiments of the exercise B1_1_follow_the_path in Webots (hidden, on a copy), and four more runs.
Result: B1/B1_part1_webots_results.json, used by the slide "What we measured", its picture and the chapter.
result: time, average and largest distance, calculated by the exercise from every step (100 per second), here not rounded.
track: every fifth step (time, x, y, distance), and the last one. If the robot arrived, the last one lies on the finish line.

    .venv/bin/python B1/B1_part1_webots_experiments.py            all of them
    .venv/bin/python B1/B1_part1_webots_experiments.py 5b 6b      only these, the others are kept
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

OUT = ROOT + '/B1/B1_part1_webots_results.json'
EXPERIMENTS = [
    ('1', {}),
    ('2', {'LOOKAHEAD': '0.10'}),
    ('3', {'LOOKAHEAD': '0.60'}),
    ('4', {'SPEED': '1.0'}),
    ('5', {'SPEED': '1.0', 'LOOKAHEAD': '0.15', 'LOOKAHEAD_TIME': '0.3'}),
    ('6', {'SPEED': '1.0', 'SIDE_LIMIT': '0.5'}),
    ('7', {'LOOKAHEAD': '0.10', 'DELAY': '0.0'}),
    ('3b', {'LOOKAHEAD': '0.80'}),
    ('4b', {'SPEED': '0.8'}),
    ('5b', {'LOOKAHEAD': '0.15', 'LOOKAHEAD_TIME': '0.3'}),
    ('6b', {'SPEED': '1.0', 'LOOKAHEAD': '0.15', 'LOOKAHEAD_TIME': '0.3', 'SIDE_LIMIT': '0.5'}),
]


def main():
    only = sys.argv[1:]
    results = json.load(open(OUT)) if only else {}
    for name, values in EXPERIMENTS:
        if only and name not in only:
            continue

        def prepare(copy):
            """The copy also writes its log (time, x, y, distance) into a file."""
            f = copy / 'controllers' / 'follow' / 'tools.py'
            t = f.read_text(encoding='utf-8')
            line = '    print(("Arrived" if'
            assert t.count(line) == 1
            save = f"""    import json
    json.dump([[seconds, average, largest], log[::5] + (log[-1:] if (len(log) - 1) % 5 else [])], open({str(copy.parent / "track.json")!r}, "w"))
"""
            f.write_text(t.replace(line, save + line), encoding='utf-8')
            w = next((copy / 'worlds').glob('*.wbt'))
            w.write_text(w.read_text(encoding='utf-8').replace('showWindow TRUE', 'showWindow FALSE'), encoding='utf-8')

        with Run('B1_1_follow_the_path', values, prepare=prepare) as run:
            run.wait('Distance from the path', 90)
            text = [l for l in run.output().splitlines() if 'Distance from the path' in l][-1]
            result, track = json.load(open(run.folder / 'track.json'))
        results[name] = {'values': values, 'text': text.strip(), 'result': [round(v, 4) for v in result], 'track': [[round(v, 4) for v in r] for r in track]}
        print(name, values, results[name]['result'], text.strip(), flush=True)
    json.dump(results, open(OUT, 'w'))


if __name__ == '__main__':
    main()
