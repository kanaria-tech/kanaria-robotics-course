"""Formulas of deck E4. Run with TeX in the path, see docs/HOWTO.md:

export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"
.venv/bin/python E4/E4_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ── main part
        'stop': r's = \underbrace{v\,T}_{\text{reaction}} + \underbrace{\frac{v^2}{2a}}_{\text{braking}} = 1.2\cdot\ct{0.263} + \frac{1.2^2}{2\cdot 1.0} = 0.32 + 0.72 = 1.04\,\mathrm{m}',
        'pairs': r'\frac{n\,(n-1)}{2} = \frac{12 \cdot 11}{2} = \ca{66}\ \text{pairs}',
        'drop': r'\ca{U} = U_0 - R\,I = 25\,\mathrm{V} - 0.25\,\Omega \cdot 30.5\,\mathrm{A} = \ca{17.4\,\mathrm{V}}',
        'even': r'36{,}000 + 260\,n = 900\,n \quad\Rightarrow\quad n = \frac{36{,}000}{640} \approx \ct{56}',
        'avail': r'A = \frac{\cs{\text{time it works}}}{\cs{\text{time it works}} + \ca{\text{repair}}} \qquad \frac{60}{60+8} = \ca{88\%} \qquad \frac{60}{60+0.5} = \ck{99\%}',
        'chain': r'R = \cs{0.99}^{\,n} \qquad n = 10\!:\ 90.4\% \qquad n = 50\!:\ \ca{60.5\%}',
        'tree': r'P = 1 - (1-0.02)\,(1 - 0.05\cdot 0.10) = 0.0249 \approx \ca{25\ \text{of}\ 1{,}000}',
        # ── Go deeper
        'spiral': r'\ct{m} = m_0 + \cs{a}\,\ct{m} + \ca{b\,T}\,\ct{m} \quad\Rightarrow\quad \ct{m} = \frac{m_0}{1 - \cs{a} - \ca{b\,T}}',
        'dip': r'I_m = \frac{d\,(U_0 - R\,I_0) - e}{R_m + d^2 R} \qquad \ca{U} = U_0 - R\,(d\,I_m + I_0)',
        'loop': r'\ca{u} = M\,\frac{\Delta I}{\Delta t} \qquad M = \frac{\mu_0\,L}{2\pi}\,\ln\frac{d+w}{d}',
        'again': r'n \ge \frac{\ln 0.05}{\ln(1-p)} \qquad p = 0.2\!:\ n = \ct{14} \qquad p = 0.05\!:\ n = \ct{59}',
        'rel': r'R(t) = e^{-t/\mathrm{MTBF}} \qquad R(4{,}000) = 94\% \qquad R(60{,}000) = \ca{37\%}',
        'series': r'\frac{1}{M} = \frac{1}{M_1} + \frac{1}{M_2} + \dots + \frac{1}{M_n}',
        'beta': r'Q = \ca{\beta\,q} + \big((1-\beta)\,q\big)^2 = \ca{0.1\cdot 0.01} + (0.9\cdot 0.01)^2 = 0.00108',
        'chi': r'\frac{2T}{\chi^2_{0.95}(2r+2)} \;\le\; \mathrm{MTBF} \;\le\; \frac{2T}{\chi^2_{0.05}(2r)}',
        'age': r'C(T) = \frac{\cs{c_p\,R(T)} + \ca{c_f\,(1 - R(T))}}{\int_0^{T} R(t)\,dt}',
        'cut': r'P \approx \ca{p_{\text{lid}}} + \ct{p_{\text{stand}}\;p_{\text{ice}}} \qquad 0.020 + 0.005 = 0.025',
    },
    'E4_eq_',
)
