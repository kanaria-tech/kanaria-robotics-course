"""many variants in ONE Webots session: after each report the controller file is changed and the world reloaded.
run(project, controllerfile, world, [(name, text of the controller)], end) -> prints; the session waits in the queue of
tools/run_exercise.py like everybody else, because only one Webots runs at a time on this computer"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import time

import wb

BATCH = '''import os
from controller import Supervisor
s = Supervisor()
t = int(s.getBasicTimeStep())
print("LOADED", flush=True)
while s.step(t * 5) != -1:
    if os.path.exists(%r):
        os.remove(%r)
        s.worldReload()
'''


def run(proj, ctl, world, vs, end='End of the report', limit=560):
    def prepare(copy):
        go = str(copy / 'go')
        (copy / 'controllers/batch').mkdir()
        (copy / 'controllers/batch/batch.py').write_text(BATCH % (go, go), encoding='utf-8')
        (copy / 'controllers' / ctl).write_text(vs[0][1], encoding='utf-8')
        with open(copy / 'worlds' / world, 'a', encoding='utf-8') as f:
            f.write('\nRobot { name "batch" controller "batch" supervisor TRUE }\n')

    print('waiting for Webots', flush=True)
    res, at = {}, 0
    with wb.Run(proj, world=world, prepare=prepare, options=['--no-rendering']) as r:
        T0 = time.time()
        for i, (n, txt) in enumerate(vs):
            if i:
                (r.copy / 'controllers' / ctl).write_text(txt, encoding='utf-8')
                (r.copy / 'go').touch()
            t0 = time.time()
            while time.time() - T0 < limit and r.running():
                time.sleep(0.5)
                o = r.output(True)[at:]
                if end in o or 'Traceback' in o:
                    time.sleep(0.6)
                    break
            o = r.output(True)
            new, at = o[at:], len(o)
            res[n] = '\n'.join(l for l in new.split('\n') if not wb.JUNK.search(l) and 'LOADED' not in l and 'erminating' not in l)
            print(f'## {n}  [{time.time()-t0:.0f} s wall]\n{res[n]}', flush=True)
            if time.time() - T0 > limit:
                print('LIMIT')
                break
            if not r.running():
                print('Webots is not running any more')
                break
    return res
