"""Formulas of lecture B4 as pictures.   Set the TeX path first, see docs/HOWTO.md.   .venv/bin/python B4/B4_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
v = r'\mathbf{v}'
qd = r'\dot{\mathbf q}'
render(
    {
        # ------------------------------------------------ main part
        'rule': r'\ca{v_{\text{wheels}}}=4\;(\cs{d_{\text{hand}}}-0.60\,\text{m})',
        'tip': r'\ca{F_{\max}}=\frac{\ct{m\,g}\;\ct{b}}{\ca{z}}',
        # ------------------------------------------------ G1
        'state': r'\mathbf q=\bigl(\,\underbrace{\ca{\mathbf p,\;R}}_{\text{6, no motor}}\,,\;\underbrace{\cs{q_1,\dots,q_n}}_{\text{one motor each}}\bigr),\qquad \mathbf u=\bigl(\ca{\mathbf v_0,\boldsymbol\omega_0},\,\cs{\dot q_1,\dots,\dot q_n}\bigr)\in\mathbb R^{6+n}',
        'float': r'M(\mathbf q)\,\dot{\mathbf u}+\mathbf h(\mathbf q,\mathbf u)=\underbrace{' + b(r'\ca{0}\\ \cs{\boldsymbol\tau}') + r'}_{\text{motors}}+\sum_c J_c^{\mathsf T}\ct{\mathbf f_c}',
        'six': r'\text{upper six rows:}\qquad m\,(\ddot{\mathbf c}-\mathbf g)=\sum_c\ct{\mathbf f_c},\qquad \dot{\mathbf k}=\sum_c(\mathbf p_c-\mathbf c)\times\ct{\mathbf f_c}',
        # ------------------------------------------------ G2
        'jac': r'\cs{\mathbf v_{\text{hand}}}=' + b(r'\cx{\dot x}\\ \cy{\dot y}') + '=' + b(r'1&-\ell\sin a-\ell\sin c&-\ell\sin c\\0&\ell\cos a+\ell\cos c&\ell\cos c') + b(r'\ca{v}\\ \ct{\dot q_1}\\ \cs{\dot q_2}') + r',\quad a=q_1,\;c=q_1+q_2',
        'jacnum': r'J=' + b(r'1&0.290&-0.127\\0&0.600&0.432'),
        'pinv': qd + r'=W^{-1}J^{\mathsf T}\bigl(JW^{-1}J^{\mathsf T}\bigr)^{-1}\cs{' + v + r'}\quad\text{minimises}\quad ' + qd + r'^{\mathsf T}W' + qd,
        'null': qd + r'=J^{+}\cs{' + v + r'}+\bigl(I-J^{+}J\bigr)\,\ct{\mathbf z}',
        # ------------------------------------------------ G3
        'mom': r'\mathbf h_G=' + b(r'm\,\dot{\mathbf c}\\ \mathbf k') + r'=A_G(\mathbf q)\,\mathbf u,\qquad \dot{\mathbf h}_G=' + b(r'm\,\mathbf g+\sum_c\ct{\mathbf f_c}\\ \sum_c(\mathbf p_c-\mathbf c)\times\ct{\mathbf f_c}'),
        # ------------------------------------------------ G4
        'cwc': r'\sum_c\ct{\mathbf f_c}=-m\,\mathbf g,\qquad \sum_c(\mathbf p_c-\mathbf c)\times\ct{\mathbf f_c}=\mathbf 0,\qquad \bigl|\ct{\mathbf f_c^{\,t}}\bigr|\le\mu_c\,\ct{f_c^{\,n}}',
        'hand': r'\Delta x=\frac{\ca{N}\,(\ca{z_h}+\mu_h\,\cs{\ell_h})}{m\,g}',
        # ------------------------------------------------ G5
        'qpcost': r'\min_{\dot{\mathbf u},\,\boldsymbol\tau,\,\mathbf f}\;\sum_i w_i\,\bigl\|J_i\,\dot{\mathbf u}+\dot J_i\mathbf u-\cs{\mathbf a_i^{\,*}}\bigr\|^2+\varepsilon\,\|\mathbf f\|^2',
        'qpcon': r'\begin{aligned}\text{physics:}\quad&M\dot{\mathbf u}+\mathbf h=S^{\mathsf T}\boldsymbol\tau+\textstyle\sum_c J_c^{\mathsf T}\ct{\mathbf f_c}\\ \text{feet stay:}\quad&J_c\,\dot{\mathbf u}+\dot J_c\,\mathbf u=\mathbf 0\\ \text{grip:}\quad&|\ct{f_c^{x}}|,\,|\ct{f_c^{y}}|\le\tfrac{\mu}{\sqrt2}\,\ct{f_c^{z}},\quad \ct{f_c^{z}}\ge0\\ \text{motors:}\quad&\boldsymbol\tau_{\min}\le\boldsymbol\tau\le\boldsymbol\tau_{\max}\end{aligned}',
        'toy': r'\min_{\ca{F},\,\ct{s}}\;\Bigl(\tfrac{\ca{F}-F_{\text{door}}}{100\,\text{N}}\Bigr)^2+0.01\Bigl(\tfrac{\ct{s}}{0.15\,\text{m}}\Bigr)^2\quad\text{with}\quad \ca{F}\,z\le0.9\,m\,g\,(b_0+k\,\ct{s}),\;\;0\le \ct{s}\le0.15\,\text{m}',
        # ------------------------------------------------ G6
        'strict': r'\min_{\mathbf x}\|A_2\mathbf x-\mathbf b_2\|^2\quad\text{among all }\mathbf x\text{ that minimise}\quad\|A_1\mathbf x-\mathbf b_1\|^2',
        'soft': r'\min_{\mathbf x}\;w\,\|A_1\mathbf x-\mathbf b_1\|^2+\|A_2\mathbf x-\mathbf b_2\|^2+0.05^2\,\|\mathbf x\|^2',
        'strictsol': r'\mathbf x=A_1^{+}\mathbf b_1+N_1(A_2N_1)^{+}\bigl(\mathbf b_2-A_2A_1^{+}\mathbf b_1\bigr),\quad N_1=I-A_1^{+}A_1',
        # ------------------------------------------------ G9
        'circ': r'x_i^2+y_i^2+A\,x_i+B\,y_i+C=0\;\;\text{(least squares)},\qquad \cs{r}=\sqrt{\tfrac{A^2+B^2}{4}-C}',
    },
    'B4_eq_',
)
