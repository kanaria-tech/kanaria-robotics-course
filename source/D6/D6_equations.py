"""The formulas of the slides of D6.    PATH with TeX first, then  .venv/bin/python D6/D6_equations.py
Colours: teal = what comes from the world, violet = what the program or the model does, orange = what the arm does, green = what is right."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D6']
import start  # noqa: E402,F401
from eq import render  # noqa: E402

render(
    {
        'g2_rule': r'\ck{\text{table}}=\ct{\text{to\_table}}(\cs{\text{camera}}),\qquad \text{m}-\text{m}=\text{m},\qquad \text{m}-\text{mm}=\ca{\text{refuse}}',
        'g5_hoare': r'\{\,\cs{\text{hand empty, place on the table}}\,\}\ \ \ca{\text{pick(place)}}\ \ \{\,\ck{\text{answer}=\text{hand holds something}}\,\}',
        'g6_seen': r'\text{seen at least once}=1-(1-\cs{p})^{\ct{n}}\ \ge\ 0.95\quad\Rightarrow\quad \ct{n}\ \ge\ \frac{\ln 0.05}{\ln(1-\cs{p})}=\frac{-3.00}{-0.0402}\approx 74.5',
        'g7_two': r'P(\text{at least two of three wrong})=3f^2(1-f)+f^3=3f^2-2f^3',
    },
    'D6_eq_',
)
