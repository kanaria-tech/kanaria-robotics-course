import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # C6_part1_eq_flags: C6, part 1, slide 15, topic C6.2
        'flags': r'2^{\,\ca{5}}=32\quad\ 2^{\,\ca{10}}=1024',
        # C6_part1_eq_arrows: C6, part 1, slide 17, topic C6.2
        'arrows': r'\text{arrows}=\cs{\text{states}}\times\ca{\text{events}}=6\times 3=18',
        # C6_part1_eq_dist: C6, part 1, slide 29, topic C6.3
        'dist': r'd=\ca{v\,t}+\frac{v^2}{2a}',
        # C6_part1_eq_distn: C6, part 1, slide 29, topic C6.3
        'distn': r'1.0\cdot 0.45+\frac{1.0^2}{2\cdot 2}=0.45+0.25=\ca{0.70\,\text{m}}',
        # C6_part1_eq_wait: C6, part 1, slide 27, topic C6.3
        'wait': r'\text{mean wait}=\frac{\text{period}}{2}',
        # C6_part1_eq_chain: not on a slide
        'chain': r'0.99^{5}=0.951\qquad 0.99^{20}=0.818',
        # C6_part1_eq_res: C6, part 1, slide 35, topic C6.7
        'res': r'\ca{r}=\bigl|\,\cs{\omega_{\text{wheels}}}-\ct{\omega_{\text{gyro}}}\,\bigr|>0.15\;\;\text{for}\;0.3\,\text{s}',
        # C6_part1_eq_op: C6, part 1, slide 39, topic C6.7
        'op': r'20\;\text{robots}\times\frac{\ca{1}\;\text{call}}{2\,\text{h}}\times 3\,\text{min}=\ca{30\,\frac{\text{min}}{\text{h}}}',
    },
    'C6_part1_eq_',
)
