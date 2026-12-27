"""Equations of lecture E6. First: export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"

    .venv/bin/python E6/E6_equations.py

Colours: private key violet, public key green, message orange. The numbers are checked in E6/E6_numbers.py."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib']
import start  # noqa: F401  goes to the main folder
from eq import render

render(
    {
        'keys': r'n=3\cdot 11=33,\qquad \ck{e}\cdot\ct{d}=\ck{3}\cdot\ct{7}=21=1+1\cdot(3-1)(11-1)',
        'sign': r's=\ca{m}^{\,\ct{d}}\bmod n=\ca{5}^{\,\ct{7}}\bmod 33=78125\bmod 33=14',
        'check': r's^{\,\ck{e}}\bmod n=14^{\,\ck{3}}\bmod 33=2744\bmod 33=\ca{5}',
        'hmac': r'\text{seal}=H\bigl((\ct{k_0}\oplus a)\,\|\,H((\ct{k_0}\oplus b)\,\|\,\ca{m})\bigr)',
        'chain': r'h_i=H\bigl(h_{i-1}\,\|\,\ca{\text{line}_i}\bigr)',
        'alarm': r'P(\text{at least }k)=\sum_{i=k}^{20}\binom{20}{i}\,0.02^{\,i}\,0.98^{\,20-i}',
    },
    'E6_eq_',
)
