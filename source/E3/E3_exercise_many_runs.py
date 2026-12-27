"""Is it luck? All settings of the exercise E3_guardian with other random numbers, without Webots (E3_fake_webots).
Run 0 uses the numbers of the exercise: 1, 2, 3 for the random driver, the noise and the plan of the dummies. Run k uses 10k+1, 10k+2, 10k+3.

    python3 E3/E3_exercise_many_runs.py        ten other runs, about three minutes -> E3_exercise_many_runs.json
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from shutil import copytree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
from E3_exercise_without_webots import P, V, st

LAST = re.compile(r'12 trips in (\d+) s\.\s+Contacts: (\d+)(?:, the fastest with ([\d.]+))?.*?dummy: (\d+) cm', re.S)
SEEDS = 'random.Random(1), random.Random(2), random.Random(3)'

if __name__ == '__main__':
    results = {name: [] for name in V}
    for k in range(11):
        with tempfile.TemporaryDirectory() as folder:
            copytree(P, folder + '/guardian')
            tools = folder + '/guardian/tools.py'
            text = open(tools).read()
            assert text.count(SEEDS) == 1
            open(tools, 'w').write(text.replace(SEEDS, f'random.Random({10 * k + 1}), random.Random({10 * k + 2}), random.Random({10 * k + 3})') if k else text)
            for name, values in V.items():
                out = subprocess.run([sys.executable, '-c', st(**values)], cwd=folder + '/guardian', capture_output=True, text=True, timeout=120,
                                     env={'PYTHONPATH': f'{ROOT}/E3/E3_fake_webots:{folder}/guardian', 'PYTHONDONTWRITEBYTECODE': '1'})
                m = LAST.search(out.stdout)
                assert m, (name, k, out.stdout[-200:], out.stderr[-400:])
                results[name].append(dict(run=k, seconds=int(m[1]), contacts=int(m[2]), fastest=float(m[3] or 0), closest=int(m[4])))
    for name, r in results.items():
        print(f'{name:22} contacts {[x["contacts"] for x in r]}  fastest {max(x["fastest"] for x in r[1:])}  closest (cm) {min(x["closest"] for x in r[1:])}  s {min(x["seconds"] for x in r)}-{max(x["seconds"] for x in r)}')
    json.dump(results, open(ROOT + '/E3/E3_exercise_many_runs.json', 'w'), indent=1)
