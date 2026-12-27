"""Formulas of lecture E8 as pictures.   Set the TeX path first, see docs/HOWTO.md.   .venv/bin/python E8/E8_equations.py"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E8']
import start  # noqa: E402,F401
from eq import render  # noqa: E402

render(
    {
        # ------------------------------------------------ main part
        'wheel': r'\ca{M}=\ca{F}\;r',
        'cell': r'\cp{U}=\cp{U_0}-R\;\ca{I}',
        'string': r'\ct{e}=\frac{8\,b\,\ck{s}}{L^2}',
        # ------------------------------------------------ G1
        'force': r'\ca{F}=m\,g\,(\sin\alpha+c_r)',
        'one': r'\ca{M}=\frac{\ca{F}}{2}\;\frac{d}{2},\qquad n=\frac{60\,v}{\pi\,d}',
        'pick': r'\frac{\ca{M}}{\ca{M_{\text{held}}}}+\frac{n}{n_0}\le 0.85,\qquad \ca{M_{\text{held}}}=\ca{M_{\text{sheet}}}\,\frac{\cp{U}}{U_{\text{sheet}}},\quad n_0=n_{\text{sheet}}\,\frac{\cp{U}}{U_{\text{sheet}}}',
        # ------------------------------------------------ G2
        'balance': r'\ca{P}=\cp{U}\,I=(\cp{U_0}-R\,I)\,I\quad\Rightarrow\quad I=\frac{\cp{U_0}-\sqrt{\cp{U_0}^{\,2}-4R\,\ca{P}}}{2R}',
        'most': r'\ca{P_{\max}}=\frac{\cp{U_0}^{\,2}}{4R}',
        'two': r'R=\frac{\cp{U_{\text{rest}}}-\cp{U_{\text{load}}}}{I_{\text{load}}-I_{\text{rest}}}',
        # ------------------------------------------------ G3
        'side': r'y\approx\frac{\ct{e}\,x^2}{2\,b}',
        'sag': r'\ck{s}=\frac{L^2}{8\,\rho},\quad \rho=\frac{b}{\ct{e}}\quad\Rightarrow\quad \ct{e}=\frac{8\,b\,\ck{s}}{L^2}',
        'split': r'\cs{f_{\text{left}}}=\frac{2}{2+\ct{e}},\qquad \cs{f_{\text{right}}}=\frac{2+2\ct{e}}{2+\ct{e}}',
        # ------------------------------------------------ G4
        'echo': r't=\frac{2\,d}{c}=\frac{2\cdot 4\,\text{m}}{343\,\text{m/s}}=23.3\,\text{ms}',
        # ------------------------------------------------ G5
        'earth': r'\Delta U=\ca{I}\,R_{\text{wire}}=1.8\,\text{A}\cdot0.1\,\Omega=0.18\,\text{V}',
        # ------------------------------------------------ G6
        'worst': r'\text{worst case: } t=\sum_i t_i,\qquad \text{root of the squares: } t\approx\sqrt{\textstyle\sum_i t_i^{\,2}}',
        # ------------------------------------------------ G7
        'pass': r'P(\text{pass})=\sum_{k=c}^{n}\binom{n}{k}\,\cs{p}^{\,k}(1-\cs{p})^{n-k}',
        'zero': r'\cs{p}^{\,n}\le 0.05\quad\Rightarrow\quad n\ge\frac{\ln 0.05}{\ln \cs{p}}',
    },
    'E8_eq_',
)
