import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # E1_part1_eq_cons: E1, part 1, slide 20, topic E1.2
        'cons': r'x_i \;\leftarrow\; x_i + \ca{\varepsilon}\sum_{j\,\in\,\text{neighbours}} \left(\cs{x_j}-x_i\right)',
        # E1_part1_eq_form: E1, part 1, slide 23, topic E1.2
        'form': r'x_i \;\leftarrow\; x_i + \ca{\varepsilon}\sum_{j} \Big(\left(x_j-x_i\right)-\left(\ct{o_j-o_i}\right)\Big)',
        # E1_part1_eq_msg: E1, part 1, slide 9, topic E1.1
        'msg': r'\text{all to all: } \ca{n\,(n-1)}\qquad \text{over a boss: } \ct{2\,n}\qquad \text{six neighbours: } \cs{6\,n}',
        # E1_part1_eq_odds: E1, part 1, slide 34, topic E1.5
        'odds': r'\ell = \ln\frac{p}{1-p}\qquad\quad \ell_{\text{together}} = \cs{\ell_A}+\ca{\ell_B}',
        # E1_part1_eq_credit: E1, part 1, slide 41, topic E1.7
        'credit': r'\text{my share} \;=\; \cs{R(\text{all})}\;-\;\ca{R(\text{all without me})}',
        # E1_part1_eq_frame: E1, part 1, slide 30, topic E1.5
        'frame': r'\T{A}{B} \;=\; \cs{\T{A}{a}}\;\,\ct{\T{a}{b}}\;\,\ca{\left(\T{B}{b}\right)^{-1}}',
    },
    'E1_part1_eq_',
)
render(
    {
        # E1_part2_eq_assign: not on a slide
        'assign': r'\min \sum_{i}\sum_{j} \cs{c_{ij}}\,x_{ij}\qquad \sum_j x_{ij}=1,\quad \sum_i x_{ij}=1,\quad x_{ij}\in\{0,1\}',
        # E1_part2_eq_bid: E1, part 2, slide 9, topic E1.3
        'bid': r'\text{bid} \;=\; \ct{\text{time until free}} + \cs{\text{time to the box}} - \ca{0.1\cdot\text{age of the box}}',
        # E1_part2_eq_state: E1, part 2, slide 15, topic E1.4
        'state': r'\left(100\ \text{cells}\right)^{\ca{10}\ \text{robots}} = 10^{20}\ \text{situations}',
        # E1_part2_eq_util: not on a slide
        'util': r'\cs{\rho} = \frac{20\ \text{rides}\cdot 90\ \text{s}}{3600\ \text{s}} = 50\,\%',
    },
    'E1_part2_eq_',
)
