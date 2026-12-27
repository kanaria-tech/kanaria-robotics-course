"""Formulas of D4, part 2, as pictures (LaTeX).      .venv/bin/python D4/D4_part2_equations.py
The numbers of the lecture are calculated in D4_part2_numbers.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # topic D4.5, "The same with numbers"
        'amd': r'\text{speed-up}=\frac{1}{(1-\ct{p})+\dfrac{\ct{p}}{\ca{k}}}',
        # D4.G12, waiting time with random arrivals and a fixed calculation time
        'wait': r'\frac{\text{mean waiting time}}{\cs{S}}=\frac{\ca{\rho}}{2\,(1-\ca{\rho})}\qquad\quad\ca{\rho}=\ct{\lambda}\,\cs{S}',
        # D4.G13, when does sending pay
        'trip': r'\frac{\cs{D}}{\cs{B}}+\ca{R}+\frac{\ct{W}}{\ct{F_{\text{far}}}}\;<\;\frac{\ct{W}}{\ct{F_{\text{robot}}}}',
        # D4.G17, group size
        'n': r'(1-\ca{p})^{\cs{n}}\le 0.05\quad\Rightarrow\quad\cs{n}\ge\frac{\ln 0.05}{\ln(1-\ca{p})}\approx\frac{3}{\ca{p}}',
        # D4.G17, robots hit on average with waves of 10, 100 and 890
        'waves': r'E=10\,\ca{p}+(1-\ca{p})^{10}\cdot 100\,\ca{p}+(1-\ca{p})^{110}\cdot 890\,\ca{p}',
        # D4.G19, a neuron without decimal numbers
        'th': r'\sum_i w_i x_i\ge\ca{\theta}\quad\Longleftrightarrow\quad n-\operatorname{popcount}(\ct{w}\oplus\cs{x})\;\ge\;\frac{n+\ca{\theta}}{2}',
        # D4.G21, straight-through estimator
        'ste': r'\text{forward: }\;b=\operatorname{sign}(\ct{w})\qquad\qquad\text{backward: }\;\frac{\partial b}{\partial \ct{w}}\approx\begin{cases}1&|\ct{w}|\le 1\\0&\text{otherwise}\end{cases}',
        # D4.G25, leaky integrate-and-fire
        'lif': r'\tau\,\frac{dv}{dt}=-v+\cs{I(t)}\qquad\text{if }v\ge 1:\ \ca{\text{spike}},\ v\leftarrow 0',
        'rate': r'T=\tau\,\ln\frac{\cs{I}}{\cs{I}-1}\qquad(\cs{I}>1)',
    },
    'D4_part2_eq_',
)
