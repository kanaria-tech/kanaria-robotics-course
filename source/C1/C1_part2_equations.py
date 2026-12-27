import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # C1_part2_eq_wheel: "From one speed to two wheels", topic C1.4
        'wheel': r'\ca{\omega_{L}}=\frac{\cs{v}-\ct{w}\,\tfrac{b}{2}}{r},\qquad \ca{\omega_{R}}=\frac{\cs{v}+\ct{w}\,\tfrac{b}{2}}{r}',
        # C1_part2_eq_whole: "How many pictures arrive whole?", topic C1.5
        'whole': r'P(\text{whole})=(1-\ca{p})^{\,\ct{n}}',
        # C1_part2_eq_ports: Go deeper C1.G11
        'ports': r'\text{port}=7400+250\,\ct{d}+10+2\,\ca{p}\qquad(\text{+1 for the data})',
        # C1_part2_eq_offset: Go deeper C1.G14
        'offset': r'\ct{\theta}=\frac{(t_2-t_1)+(t_3-t_4)}{2}=\frac{0.212+0.192}{2}\,\text{s}=\ct{0.202\,\text{s}}',
        # C1_part2_eq_trip: Go deeper C1.G14
        'trip': r'\ca{\delta}=(t_4-t_1)-(t_3-t_2)=0.021\,\text{s}-0.001\,\text{s}=\ca{0.020\,\text{s}}',
        # C1_part2_eq_mav: Go deeper C1.G18
        'mav': r'\frac{57{,}600\ \text{bit/s}}{10\ \text{bit per byte}\cdot 21\ \text{bytes}}\approx\ca{274}\ \text{heartbeats per second}',
    },
    'C1_part2_eq_',
)
