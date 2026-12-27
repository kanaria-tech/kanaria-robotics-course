import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

# The equations of part 1 are in C5_part1_equations.py.
render(
    dict(
        # main slides
        # C5_part2_eq_R: "A car cannot go sideways", C5.4
        R=r'\ca{R}=\frac{\cs{L}}{\tan\ct{\delta}}=\frac{2.7\ \text{m}}{\tan 35^\circ}=\ca{3.9\ \text{m}}',
        # C5_part2_eq_v: "How fast along the way?", C5.5
        v=r'\ca{v}=\sqrt{\cs{a}\cdot\ct{R}}',
        # C5_part2_eq_cov: "Lanes must overlap", C5.6
        cov=r'\text{spacing}=\cs{\text{width}}-2\cdot\ca{\text{error}}',
        # C5_part2_eq_drone: "Field, hull, roof", C5.6
        drone=r'w=2\,\cs{h}\,\tan\!\big(\tfrac{\ct{\varphi}}{2}\big)',
        # Go deeper
        # C5_part2_eq_guess: C5.G11
        guess=r'h(x,y,\theta)=\max\big(\cs{h_{\text{car}}(x,y,\theta)},\ \ct{h_{\text{map}}(x,y)}\big)',
        # C5_part2_eq_ca: C5.G12
        ca=r'\Delta s=\frac{\cs{d}}{\ca{\mu}}',
        # C5_part2_eq_grad: C5.G12
        grad=r'\frac{\partial d}{\partial q}=\ct{n}^{\mathsf T}\,\cs{J_p(q)}',
        # C5_part2_eq_pass: C5.G13
        **{'pass': r'v_{i+1}^2\le v_i^2+2\,\ca{a}\,\Delta s'},
        # C5_part2_eq_grip: C5.G13
        grip=r'\left(\frac{\ct{v^2/R}}{a_{\text{side}}}\right)^{\!2}+\left(\frac{\ca{\dot v}}{a_{\text{along}}}\right)^{\!2}\le 1',
        # C5_part2_eq_topp: C5.G13
        topp=r'\ca{\tau_i}=\cs{m_i(s)}\,\ddot s+\ct{c_i(s)}\,\dot s^{2}+g_i(s),\qquad |\ca{\tau_i}|\le\tau_i^{\max}',
        # C5_part2_eq_law: C5.G14
        law=r'\text{dirty}=e^{-\ca{x}},\qquad \ca{x}=\frac{\cs{w}\,v\,t}{A}',
        # C5_part2_eq_time: C5.G15
        time=r'T\approx\frac{A}{w\,v}+\frac{\cs{B(\theta)}}{w}\,\ca{t_{\text{turn}}}',
        # C5_part2_eq_orders: C5.G16
        orders=r'\frac{(n-1)!}{2}=\frac{19!}{2}=6.1\times 10^{16}',
        # C5_part2_eq_short: C5.G17
        short=r'\cs{\ell(u,v)}+\cs{\ell(v,w)}<\ca{d_{\text{without }v}(u,w)}',
        # C5_part2_eq_bellman: C5.G18
        bellman=r'V(s)=\min_{a}\Big[\,\ca{c(s,a)}+\sum_{s^{\prime}}\ct{p(s^{\prime}\mid s,a)}\,V(s^{\prime})\,\Big]',
        # C5_part2_eq_sure: C5.G19
        sure=r'\hat p\ \pm\ 2\sqrt{\frac{\hat p\,(1-\hat p)}{\ca{n}}}',
        # for the book and for C7
        # C5_part2_eq_wishes: the sum of the wishes in the program for C5.5
        wishes=r'J=\cs{k_1\sum_i\frac{\lVert x_{i+1}-x_i\rVert^2}{\Delta s}}+\ct{k_2\sum_i\frac{\lVert x_{i-1}-2x_i+x_{i+1}\rVert^2}{\Delta s^3}}+\ca{k_3\sum_i\max\big(0,\,D_0-d(x_i)\big)^2\Delta s}',
        # C5_part2_eq_tries: tries that do not depend on each other
        tries=r'P=1-(1-\ct{p})^{\ca{n}}',
    ),
    'C5_part2_eq_',
)
