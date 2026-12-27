"""Formulas of C6, part 2.   export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"; .venv/bin/python C6/C6_part2_equations.py"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # C6.4 the price of a drive. too close: 1 or 0
        'price': r'\text{price}=\ca{w_1}\cdot\text{late}+\ca{w_2}\cdot\text{hard}+\ca{w_3}\cdot\text{off lane}+1000\cdot\text{too close}',
        # C6.6 useful times possible
        'useful': r'\text{score}=\ct{\text{useful}}\times\cs{\text{possible}}',
        # C6.G12 the problem and one step
        'problem': r'\Pi=\langle F,\;A,\;I,\;G\rangle',
        'action': r'a=\langle\cs{\text{pre}(a)},\;\ck{\text{add}(a)},\;\ca{\text{del}(a)}\rangle',
        'step': r"s'=\bigl(s\setminus\ca{\text{del}(a)}\bigr)\cup\ck{\text{add}(a)}\qquad\text{if }\;\cs{\text{pre}(a)}\subseteq s",
        # C6.G13 two hints
        'hint': r'h(p)=0\;\text{ if }p\in s,\qquad h(p)=\min_{a:\;p\in\text{add}(a)}\bigl(1+h(\text{pre}(a))\bigr)',
        'hmax': r'h_{\max}(P)=\max_{p\in P}h(p)',
        'hadd': r'h_{\text{add}}(P)=\sum_{p\in P}h(p)',
        # C6.G16 what must be true before a step
        'regress': r'N_i=\bigl(N_{i+1}\setminus\ck{\text{add}(a_i)}\bigr)\cup\cs{\text{pre}(a_i)}',
        # C6.G17 one look
        'look': r"b'=\frac{0.9\,b}{0.9\,b+0.2\,(1-b)}",
        # C6.G18 expected price
        'expected': r'\text{price}(d)=\sum_{f}\ct{p(f)}\cdot\ca{c(d,f)}',
    },
    'C6_part2_eq_',
)
