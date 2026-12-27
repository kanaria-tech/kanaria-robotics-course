"""Which lecture is running?  Every lecture has its own folder for meshes (<lecture>/mesh) and for temporary files (/tmp/robotics/<lecture>).
The lecture is taken from the name of the script (A2_part1_animations_3d.py -> A2) or from the environment variable MOD."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package


def mod():
    m = os.environ.get('MOD')
    if not m:
        q = re.match(r'([A-E]\d)_', os.path.basename(sys.argv[0] or ''))
        m = q.group(1) if q else 'X0'
    return m.upper()


def tmp(sub=''):
    d = f'/tmp/robotics/{mod()}/{sub}'.rstrip('/')
    os.makedirs(d, exist_ok=True)
    return d


os.makedirs(tmp(), exist_ok=True)
for _d in ('pictures', 'animations', 'equations'):
    os.makedirs(f'{ROOT}/{_d}', exist_ok=True)
