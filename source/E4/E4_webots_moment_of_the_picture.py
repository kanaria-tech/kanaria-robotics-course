"""How much does the measured way of the exercise E4_one_small_wish depend on luck?

The nurse of a copy stands at ten slightly different places, 3.84 cm apart. The robot computer needs 0.32 s for one picture of the
excellent eyes, and in this time the robot drives 38.4 cm. So the ten runs cover all moments between two pictures evenly.
Webots stays hidden, one run after the other. Prints the way until the robot stands, with four digits, and counts the runs above the limit.

    python3 E4/E4_webots_moment_of_the_picture.py              design 4 (excellent eyes on the robot computer), ten runs
    python3 E4/E4_webots_moment_of_the_picture.py 5            another design: 0 (today) or 5 (compressed eyes)

The result is written to E4/E4_webots_moment_of_the_picture.txt.
"""
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

W = dict(SEE_FROM=4.0, COMPUTER='robot computer')
DESIGNS = {'0': {}, '4': dict(W, EYES='excellent'), '5': dict(W, EYES='compressed')}
LIMIT = 1.40
FOLDER = tempfile.mkdtemp(prefix='moment_')


def way(name, k):
    copy = f'{FOLDER}/{name}_{k}'
    shutil.copytree(ROOT + '/webots_exercises/E4_one_small_wish', copy, ignore=shutil.ignore_patterns('__pycache__', 'panel_results.json', '* 2*'))
    file = copy + '/controllers/courier/tools.py'
    text = open(file, encoding='utf-8').read()
    for old, new in (('NURSE_X = 12.45 ', f'NURSE_X = {12.45 - 0.0384 * k:.4f} '), ('p["stop"], way, 2, "m"', 'p["stop"], way, 4, "m"')):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    open(file, 'w', encoding='utf-8').write(text)
    with Run(copy, {n: repr(v) for n, v in DESIGNS[name].items()}) as r:
        r.wait('End of the report', 120)
        report = r.output().split('calculated  measured')[1]  # the table of the budgets before it has the same words
        return float(re.search(r'\nway until it stands +[\d.]+ +([\d.]+) m', report)[1])


if __name__ == '__main__':
    name = sys.argv[1] if sys.argv[1:] else '4'
    ways = [way(name, k) for k in range(10)]
    text = (f'design {name} {DESIGNS[name]}: ' + ' '.join(f'{w:.4f}' for w in ways)
            + f'\n   from {min(ways):.3f} to {max(ways):.3f} m, {sum(w > LIMIT for w in ways)} of {len(ways)} runs above {LIMIT:.2f} m\n')
    print(text)
    if name == '4':
        open(ROOT + '/E4/E4_webots_moment_of_the_picture.txt', 'w').write(text)
