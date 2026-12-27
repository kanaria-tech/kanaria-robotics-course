"""Equations of lecture A1 (only the Go deeper part uses them).   python3 A1/A1_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # A1.G5 two wheels
        'v': r'v=\frac{r}{2}\,(\ca{\omega_R}+\ca{\omega_L})',
        'turn': r'\Omega=\frac{r}{L}\,(\ca{\omega_R}-\ca{\omega_L})',
        'radius': r'\rho=\frac{v}{\Omega}=\frac{L}{2}\cdot\frac{\ca{\omega_R}+\ca{\omega_L}}{\ca{\omega_R}-\ca{\omega_L}}',
        # A1.G6 errors
        'const': r'y=\tfrac12\,b\,d^{2}',
        'random': r'\sigma_y=\sigma\,\sqrt{d^{3}/3}',
        # A1.G7 delay
        'dde': r'\dot x(t)=\ct{K}\,\bigl(x^{*}-x(t-\cs{\tau})\bigr)',
        'char': r's=-\ct{K}\,e^{-s\cs{\tau}}',
        'edge': r'\ct{K}\cs{\tau}\le\tfrac1e\approx0.37\quad\text{no overshoot}\qquad\quad \ct{K}\cs{\tau}<\tfrac{\pi}{2}\approx1.57\quad\text{stable}',
        # A1.G8 contact
        'grip': r'2\,\mu\,\ca{F}\ \ge\ m\,g',
        'stiff': r'\Delta \ca{F}=k\,\Delta x',
        # A1.G9 tests
        'zero': r'(1-p)^{n}=0.05',
        'three': r'p=1-0.05^{1/n}\approx\frac{3}{n}',
        'retry': r'q_{\text{step}}=1-(1-q)^{2}',
        # A1.G10 payback
        'pay': r'n=\frac{-\ln\,(1-i\,C/S)}{\ln\,(1+i)}',
    },
    'A1_eq_',
)
