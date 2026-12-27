"""All formulas of E5 (slides). PATH must contain LaTeX.   .venv/bin/python E5/E5_equations.py"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # main slides
        'cut': r'\ct{p_{\min}} = \frac{\cs{K}}{\cs{K}+\ca{M}}',
        'pay': r'N = \frac{\cs{20{,}000\,€}}{2.00\,€-\ca{0.40\,€}} = 12{,}500'.replace('€', r'\text{\texteuro}'),
        'payback': r'\text{pay-back} = \frac{\cs{\text{price}}}{\text{saving} - \ca{\text{service}}}',
        'light': r't = \frac{d}{c} = \frac{225\ \text{million km}}{300{,}000\ \text{km/s}} = 750\ \text{s} = 12.5\ \text{min}',
        # E5.G1
        'risk': r'\text{spray: }(1-\ct{p})\,\cs{K}\qquad\quad\text{leave: }\ct{p}\,\ca{M}',
        'derive': r'(1-\ct{p})\,\cs{K} < \ct{p}\,\ca{M}\quad\Rightarrow\quad \ct{p} > \frac{\cs{K}}{\cs{K}+\ca{M}} = \frac{60}{60+10} = 0.86',
        # E5.G2
        'odds': r'\frac{\ct{p}}{1-\ct{p}} \;=\; \frac{q}{1-q}\,\times\,\cs{f}',
        'oddsn': r'\frac{0.9}{0.1}\times\cs{\tfrac{1}{43}} = 0.21 \;\Rightarrow\; \ct{p}=0.17\qquad\quad \frac{0.9}{0.1}\times\ca{148} = 1{,}332 \;\Rightarrow\; \ct{p}=0.999',
        # E5.G3
        'pixel': r'\cs{X} = \frac{u}{f}\,h = \frac{53}{132.4}\times 1.02\,\text{m} = 0.41\,\text{m}',
        'early': r'\text{error} = \cs{v}\,\ca{t_v} = 0.5\,\tfrac{\text{m}}{\text{s}}\times 0.15\,\text{s} = 7.5\,\text{cm}',
        # E5.G4
        'npv': r'V = -\ca{C} + \sum_{n=1}^{L}\frac{\cs{S}-U}{(1+i)^{n}}',
        # E5.G5
        'foot': r'\ct{g} = \frac{\ca{B} + \cs{E}\,m}{N} = \frac{462\,\text{kg} + 6{,}913\,\text{kWh}\times 0.546\,\tfrac{\text{kg}}{\text{kWh}}}{21.6\ \text{million}} = 0.20\,\text{g}',
        # E5.G6
        'rr': r'\ct{R} = \frac{12/200}{24/200} = \frac{6\%}{12\%} = 0.50',
        'ci': r'\ln\ct{R}\;\pm\;1.96\,\sqrt{\frac{1}{a}-\frac{1}{n_a}+\frac{1}{b}-\frac{1}{n_b}}',
        # E5.G7
        'step': r'\cs{\bar v} = \frac{L}{\dfrac{L}{v} + 2\,\ca{T}}',
        'slip': r'L \le \frac{\text{free space}}{\text{slip}} = \frac{0.5\,\text{m}}{0.10} = 5\,\text{m}',
        # E5.G8
        'dead': r'e(t) \approx v\,t\,\sin\ct{\delta} + \ca{c}\,t',
        'sound': r'r = \tfrac{1}{2}\,\cs{c_s}\,t = \tfrac{1}{2}\times 1{,}500\,\tfrac{\text{m}}{\text{s}}\times 1.20\,\text{s} = 900\,\text{m}',
        # E5.G9
        'five': r'\text{five years} = \cs{\text{price}} + 5\,(\text{service} + 250\,h\,\ca{w})',
    },
    'E5_eq_',
)
