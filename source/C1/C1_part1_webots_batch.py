"""Runs the two exercises of C1 with other settings, hidden, on copies (tools/run_exercise.py). The originals are not touched.
    python3 C1/C1_part1_webots_batch.py all1            all variants of part 1
    python3 C1/C1_part1_webots_batch.py 1vision 2be4    only these
The output of every run is added to C1/C1_shared_webots_results.txt."""
import os, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

V1 = {
    'base': {},
    'vision': {'VISION_TIME': '0.6'},
    'vision_alone': {'VISION_TIME': '0.6', 'VISION_ALONE': 'True'},
    'dies': {'LASER_DIES_AT': '6.0'},
    'dies_wd': {'LASER_DIES_AT': '6.0', 'WATCHDOG': '0.3'},
    'nostamp': {'USE_STAMP': 'False'},
    'stop1': {'STOP_AT': '1.0'},
    'stop12': {'STOP_AT': '1.2'},
    'dies3': {'LASER_DIES_AT': '3.0'},
    'dies3_wd': {'LASER_DIES_AT': '3.0', 'WATCHDOG': '0.3'},
}
R, S = '("reliable", 100)', '("reliable", 1)'
V2 = {
    'base': {},
    'loss2_start_be': {'LOSS': '0.2'},
    'loss4_start_be': {'LOSS': '0.4'},
    'be2': {'LOSS': '0.2', 'START': S},
    'be4': {'LOSS': '0.4', 'START': S},
    'be6': {'LOSS': '0.6', 'START': S},
    'rel2': {'LOSS': '0.2', 'START': S, 'SCAN': R, 'COMMAND': R},
    'rel4': {'LOSS': '0.4', 'START': S, 'SCAN': R, 'COMMAND': R},
    'rel4d1': {'LOSS': '0.4', 'START': S, 'SCAN': S, 'COMMAND': S},
    'cam10': {'CAMERA': '10'},
    'cam20': {'CAMERA': '20'},
    'cam30': {'CAMERA': '30'},
    'luck2': {'LOSS': '0.4', 'START': S, 'SCAN': S, 'COMMAND': S, 'LUCK': '2'},
    'luck3': {'LOSS': '0.4', 'START': S, 'SCAN': S, 'COMMAND': S, 'LUCK': '3'},
    'luck4': {'LOSS': '0.4', 'START': S, 'SCAN': S, 'COMMAND': S, 'LUCK': '4'},
    'luck5': {'LOSS': '0.4', 'START': S, 'SCAN': S, 'COMMAND': S, 'LUCK': '5'},
}
sel = sys.argv[1:]
if not sel:
    sys.exit(__doc__)
with open(ROOT + '/C1/C1_shared_webots_results.txt', 'a') as out:
    for exercise, variants, until, p in (('C1_1_mail_robot', V1, 'Messages: ', '1'), ('C1_2_bad_radio', V2, 'Radio:', '2')):
        for name, values in variants.items():
            if p + name in sel or 'all' + p in sel:
                with Run(exercise, values) as run:
                    run.wait(until + '|Traceback', 150)
                    text = run.output()
                out.write(f'## {p}{name} {values} ({datetime.date.today()})\n{text}\n')
                out.flush()
                print(p + name, text.splitlines()[-3:])
