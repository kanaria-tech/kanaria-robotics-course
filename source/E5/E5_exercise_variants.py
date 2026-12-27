import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import E5_exercise_without_webots as F

for c in [
    dict(),
    dict(LEAD=0.15),
    dict(LEAD=0.15, CUT=0.3),
    dict(LEAD=0.15, CUT=0.7),
    dict(LEAD=0.15, CUT=0.87),
    dict(LEAD=0.15, CUT=0.95),
    dict(LEAD=0.15, CUT=0.87, SPEED=0.25),
    dict(LEAD=0.15, CUT=0.87, SPEED=1.0),
    dict(LEAD=0.15, CUT=0.87, SPEED=2.0),
    dict(LEAD=0.15, CUT=0.87, NOZZLE=30),
    dict(LEAD=0.15, CUT=0.87, NOZZLE=5),
    dict(LEAD=0.15, CUT=0.87, ROWS=True),
    dict(LEAD=0.15, CUT=0.87, world='young_bed'),
    dict(LEAD=0.15, CUT=0.87, world='young_bed', ROWS=True),
]:
    t, b = F.run(**c)
    print(c)
    print(t, flush=True)
