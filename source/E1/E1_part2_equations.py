"""Equations of deck E1_2. Needs the TeX of the course on the PATH, see docs/HOWTO.md
    python3 E1/E1_part2_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        'price': r'\text{bid} \;=\; \ct{\text{steps until free}} + \cs{\text{steps to the box}} - \ca{0.1\cdot\text{age of the box}}',
        'states': r'\left(100\ \text{cells}\right)^{\ca{10}\ \text{robots}} \;=\; 10^{20}\ \text{situations}',
        # ---- E1.G11
        'dual': r'\ct{u_i}+\cs{v_j} \;\le\; c_{ij}\ \text{ everywhere} \quad\Rightarrow\quad \sum_i \ct{u_i} + \sum_j \cs{v_j} \;\le\; \text{total of every assignment}',
        # ---- E1.G12
        'eps': r'\text{value of the result} \;\ge\; \text{best value} - n\,\ca{\varepsilon}',
        'two': r'\cs{a}+d \;\le\; \cs{a} + (b+\cs{a}+c) \;\le\; 2\,(b+c)',
        # ---- E1.G19
        'rho': r'\cs{\rho} \;=\; \lambda\,\ct{S}',
        'pk': r'W \;=\; \underbrace{\cs{\rho}\,\frac{\ct{S}}{2}}_{\text{rest of the ride that runs}} + \underbrace{\lambda W\,\ct{S}}_{\text{rides before mine}} \qquad\Rightarrow\qquad W \;=\; \frac{\cs{\rho}\,\ct{S}}{2\,(1-\cs{\rho})}',
        'pkvar': r'W \;=\; \frac{\cs{\rho}\,\ct{S}}{2\,(1-\cs{\rho})}\,\left(1+\ca{\frac{\sigma^2}{S^2}}\right)',
        # ---- E1.G16
        'reach': r'\text{released way} \;\ge\; \frac{v^2}{2\,\ca{a}} + v\,\cs{t_{\text{late}}}',
    },
    'E1_part2_eq_',
)
