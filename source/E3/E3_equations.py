"""The formulas of lecture E3 as pictures. Teal: measured, violet: computed or decided, orange: the robot moves."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # main part
        'stop': r's=\underbrace{\ca{v}\,\ct{T}}_{\text{reaction}}+\underbrace{\frac{\ca{v}^2}{2\,a}}_{\text{braking}}',
        'three': r'p<\frac{3}{\cs{n}}',
        # E3.G1 the person walks
        'sep': r'S=\cs{K}\,(\ct{T}+\ca{t_{\text{stop}}})+\ca{s}+C',
        'sepn': r'S=\cs{1.6}\cdot(\ct{0.1}+\ca{0.3})+\ca{0.3}+0.2=1.14\,\text{m}',
        'lim': r'\ca{v_{\max}}=a\left(\sqrt{\ct{T}^2+\frac{2\,(\cs{d}-m)}{a}}-\ct{T}\right)',
        # E3.G2 contact
        'touch': r'\ca{F}=\ca{v}\,\sqrt{\mu\,k}\qquad \frac1\mu=\frac1{m_{\text{body}}}+\frac1{m_{\text{robot}}}',
        # E3.G5 hidden faults, two channels, common cause
        'dead': r'\text{share}\approx\frac{\ca{\lambda}\,\cs{T_{\text{test}}}}{2}',
        'two': r'\ca{\lambda_{\text{both}}}\approx\underbrace{(1-\beta)^2\,\ca{\lambda}^2\,\cs{T_{\text{test}}}}_{\text{two separate faults}}+\underbrace{\beta\,\ca{\lambda}}_{\text{one common cause}}',
        # E3.G7 failures and miles
        'fail': r'p<\frac{c_k}{\cs{n}}',
        'exact': r'\sum_{i=0}^{k}\binom{\cs{n}}{i}\,p^{i}(1-p)^{\cs{n}-i}=0.05',
        'miles': r'\cs{n}=\frac{-\ln 0.05}{\ca{r}}=\frac{3.0}{\ca{1.58\cdot10^{-8}}}=190\ \text{million miles}',
        # E3.G8 safety filter
        'cbf': r'\ca{u}=\arg\min_{u}\lVert u-\ct{u_{\text{net}}}\rVert^2\quad\text{so that}\quad \dot h(u)\ge-\alpha\,h',
        'cbf1': r'\underbrace{-(\ca{v}+\cs{w})}_{\dot h}\ge-\alpha\,h\ \Rightarrow\ \ca{v}\le\alpha\,h-\cs{w}',
    },
    'E3_eq_',
)
