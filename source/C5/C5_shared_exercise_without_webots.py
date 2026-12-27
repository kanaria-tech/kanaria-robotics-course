"""Runs a program of the exercises C5_1 and C5_2 without Webots and without the control panel (stand-ins for both: C5_fake_webots).
These programs move the robot themselves, there is no physics in them. So the numbers are the same as in Webots.

    python3 C5/C5_shared_exercise_without_webots.py webots_exercises/C5_2_clean_the_room/controllers/clean/clean.py 'PLAN="lanes"' SPACING=0.26

series(...) runs a list of settings, for C5_part1_webots_experiments.py and C5_part2_webots_experiments.py.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def series(program, settings, pattern, results, in_webots=False):
    """program: for example "C5_2_clean_the_room/controllers/clean/clean.py". Writes the line that fits to the pattern for each of the
    settings to the file results. in_webots: the same in a hidden Webots, one run after the other; it only compares with the file."""
    lines, file = [], HERE.parent / 'webots_exercises' / program
    world = next((file.parents[2] / 'worlds').glob('*.wbt')).read_text(encoding='utf-8')
    step = re.search(r'basicTimeStep (\d+)', world)[1]                              # milliseconds
    for values in settings:
        if in_webots:
            sys.path.insert(0, str(HERE.parent / 'tools'))
            from run_exercise import Run
            with Run(program.split('/')[0], values) as run:
                run.wait(pattern, 120)
                out = run.output()
        else:
            r = subprocess.run([sys.executable, '-B', __file__, str(file), *(f'{n}={v}' for n, v in values.items())],
                               capture_output=True, text=True, env={**os.environ, 'DT': step})
            out = r.stdout + r.stderr
        line = re.search(pattern, out)
        lines.append((' '.join(f'{n}={v}' for n, v in values.items()) or 'as delivered') + ' :: ' + (line[0] if line else 'NO RESULT'))
        print(lines[-1], flush=True)
    text = '\n'.join(lines) + '\n'
    if not in_webots:
        (HERE / results).write_text(text, encoding='utf-8')
    elif (HERE / results).read_text(encoding='utf-8') != text:
        sys.exit(f'Webots gives other numbers than {results}')


if __name__ == '__main__':
    program = Path(sys.argv[1])
    sys.path[:0] = [str(HERE / 'C5_fake_webots'), str(program.parent)]
    text = program.read_text(encoding='utf-8')
    for a in sys.argv[2:]:
        n, v = a.split('=', 1)
        text, k = re.subn(rf'(?m)^{n} = .*$', lambda m: f'{n} = {v}', text)
        assert k == 1, n
    text = re.sub(r'(?m)^(\w+)\.wait\(\)$', '', text)                               # do not wait until somebody stops the simulation
    exec(compile(text, str(program), 'exec'), {'__name__': '__main__'})
