"""Formulas of lecture D1, part 2.  python3 D1/D1_part2_equations.py   (needs pdflatex, see docs/HOWTO.md)
Colours: orange = what the hand does, teal = what the surface answers, violet = the thing or the model, grey = weight."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib']
import start
from eq import render

render(
    {
        # main part
        'hold': r'\ca{F}=\frac{\cg{m\,g}}{2\,\cs{\mu}}=\frac{\cg{3.43\,\text{N}}}{2\cdot\cs{0.5}}=\ca{3.43\,\text{N}}',
        'cone': r'\ca{\alpha}=\tan^{-1}\cs{\mu}\qquad \tan^{-1}\cs{0.5}=\ca{27^\circ}',
        'twist': r'\ca{M}=\cg{m\,g}\cdot\ct{\ell}=\cg{6.9\,\text{N}}\cdot\ct{0.102\,\text{m}}=\ca{0.70\,\text{Nm}}',
        'chain': r'\ca{\T{\text{base}}{\text{grasp}}}=\cs{\T{\text{base}}{\text{cup}}}\;\ct{\T{\text{cup}}{\text{grasp}}}',
        'point': r'\ca{\binom{x}{y}}=\cs{\binom{400}{100}}+\ct{\binom{0}{76}}=\ca{\binom{400}{176}}',
        'drops': r'900\cdot(1-0.933)\approx\ca{60}',
        # D1.G11
        'wrench': r'w=\begin{pmatrix}f_x\\ f_y\\ (p_x f_y-p_y f_x)/\ct{\rho}\end{pmatrix},\qquad f=\ca{n}\pm\cs{\mu}\,t',
        'closure': r'\ct{W}\,\ca{k}=0,\qquad \ca{k_i}>0\;\text{ for all }i,\qquad \operatorname{rank}\ct{W}=3',
        # D1.G12
        'eps': r'\ca{\varepsilon}=\max\Bigl(0,\;\min_{|u|=1}\;\max_{i}\;u\cdot\ct{w_i}\Bigr)',
        # D1.G13
        'pad': r'\Bigl(\frac{\cg{f}}{\cs{\mu}\,\ca{F}}\Bigr)^{2}+\Bigl(\frac{\cg{M}}{\cs{\mu}\,\ca{F}\,\ct{\bar r}}\Bigr)^{2}\le 1,\qquad \ct{\bar r}=\frac{1}{A}\int_A |r|\,dA',
        'ring': r'\cg{M}\le\frac{\ct{r}}{2}\,\bigl(\cs{\Delta p\,A}-\cg{T}\bigr),\qquad \cg{M}=\cg{T}\,\ca{a}',
        # D1.G14
        'mean': r'\ca{S(g)}=\frac{1}{n}\sum_{i=1}^{n}s(\ct{g}+\cs{e_i}),\qquad \cs{e_i}\sim\mathcal N(0,\Sigma)',
        # D1.G15
        'add': r'\text{ADD}=\frac{1}{n}\sum_{x}\bigl|\ca{\hat T}x-\cs{T}x\bigr|\qquad \text{ADD-S}=\frac{1}{n}\sum_{x}\min_{y}\bigl|\ca{\hat T}y-\cs{T}x\bigr|',
        'mssd': r'\text{MSSD}=\min_{\ct{S}}\;\max_{x}\;\bigl|\ca{\hat T}x-\cs{T}\ct{S}x\bigr|',
        # D1.G16
        'loss': r'-\bigl[\,\cs{y}\log\ct{q}+(1-\cs{y})\log(1-\ct{q})\,\bigr]',
        # D1.G17
        'retry': r'\ca{P_k}=(1-\ct{h})\,\bigl(1-(1-\cs{q})^{k}\bigr)',
        # D1.G19
        'sag': r'\ca{\delta}=\frac{\cg{q}\,L^4}{8\,\ct{EI}}\quad\Rightarrow\quad\ct{EI}=\frac{\cg{q}\,L^4}{8\,\ca{\delta}}',
        'length': r'\ct{\ell_b}=\Bigl(\frac{\ct{EI}}{\cg{q}}\Bigr)^{1/3}=108\,\text{mm}',
        'energy': r'E=\sum_{i}\frac{\ct{EI}}{2h}\,(\ca{\theta_{i+1}}-\ca{\theta_i})^2+\sum_i \cg{q}\,h\,z_i',
        # D1.G20
        'step': r'\ca{\Delta u}=-\lambda\,\ct{J}^{+}(\cs{y}-\cs{y^{*}})',
        'broyden': r'\ct{J}\leftarrow\ct{J}+\frac{(\cs{\Delta y}-\ct{J}\ca{\Delta u})\,\ca{\Delta u}^{\!\top}}{\ca{\Delta u}^{\!\top}\ca{\Delta u}},\qquad \ca{\Delta u}\text{ in units of its largest step}',
    },
    'D1_part2_new_',
)
