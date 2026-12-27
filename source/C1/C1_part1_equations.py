import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # C1_part1_eq_chain: "One box, three answers", topic C1.2
        'chain': r'{}^{\text{map}}\ct{p}={}^{\text{map}}\ca{T}_{\text{base}}\cdot{}^{\text{base}}\cs{T}_{\text{laser}}\cdot{}^{\text{laser}}p',
        # C1_part1_eq_smear: "How wrong is a wall after 0.1 seconds?", topic C1.2
        'smear': r'90\,\tfrac{^\circ}{\text{s}}\cdot \ca{0.1\,\text{s}}=9^\circ=0.157\,\text{rad},\qquad 0.157\cdot 3\,\text{m}=\ca{0.47\,\text{m}}',
        # C1_part1_eq_cam: "One hour of raw pictures fills a disk", topic C1.3
        'cam': r'1280\cdot 720\cdot 3\ \text{bytes}\cdot 30\,\tfrac{1}{\text{s}}=\ca{83\ \tfrac{\text{MB}}{\text{s}}}=\ca{299\ \text{GB per hour}}',
        # C1_part1_eq_wait: Go deeper C1.G4
        'wait': r'w_i\ \le\ \underbrace{\textstyle\sum_{j}C_j}_{\text{this round}}\;+\underbrace{\textstyle\sum_{j\ \text{before}\ i}C_j}_{\text{next round}}',
        # C1_part1_eq_lerp: Go deeper C1.G6
        'lerp': r's=\frac{t-t_0}{t_1-t_0},\qquad p(t)=(1-s)\,p_0+s\,p_1',
        # C1_part1_eq_chord: Go deeper C1.G6
        'chord': r'e=\frac{v}{|\omega|}\Bigl(1-\cos\frac{|\omega|\,T}{2}\Bigr)\ \le\ \cs{\tfrac{1}{8}\,v\,|\omega|\,T^2}',
        # C1_part1_eq_age: Go deeper C1.G8
        'age': r'\text{age}\approx\bigl(N-\tfrac12\bigr)\,T',
    },
    'C1_part1_eq_',
)
