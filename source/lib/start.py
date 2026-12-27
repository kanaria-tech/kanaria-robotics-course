"""Every script of the lectures imports this first: it goes to the main folder and makes the folders for results and temporary files."""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
os.chdir(ROOT)
for d in ('pictures', 'animations', 'equations', 'decks', '/tmp/robotics/webots', '/tmp/robotics/recordings'):
    os.makedirs(d, exist_ok=True)
for lecture in 'A0 A1 A2 A3 A4 A5 A6 B1 B2 B3 B4 C1 C2 C3 C4 C5 C6 C7 C8 C9 D0 D1 D2 D3 D4 D5 E1 E2 E3 E4 E5 E6 E7 E8'.split():
    os.makedirs('/tmp/robotics/' + lecture, exist_ok=True)
    os.makedirs(lecture + '/mesh', exist_ok=True)
    os.makedirs(lecture + '/intermediate', exist_ok=True)
