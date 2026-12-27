"""Formulas of lecture D1, part 1.  python3 D1/D1_part1_equations.py   (needs pdflatex, see docs/HOWTO.md)
Colours: teal = measured by the camera, green = known from the arm, violet = the model, orange = what we look for."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib']
import start
from eq import render

b = lambda x: r'\text{' + x + '}'
render(
    {
        # main part
        'point': r'\ca{X}=\frac{(u-u_0)\,\cs{Z}}{f}=\frac{(480-320)\cdot\cs{0.90\,\text{m}}}{594}=\ca{0.24\,\text{m}}',
        'chance': r'\text{chance}=0.79\cdot 0.79\cdot 0.79=\ca{0.49}',
        'prec': r'\text{precision}=\frac{\text{right marks}}{\text{all marks}}\qquad \text{recall}=\frac{\text{right marks}}{\text{visible things}}',
        'chain': r'\T{\text{base}}{\text{cup}}=\ck{\T{\text{base}}{\text{hand}}}\;\ca{X}\;\cs{\T{\text{camera}}{\text{cup}}}',
        'deg': r'500\,\text{mm}\cdot\tan 1^\circ=\ca{8.7\,\text{mm}}',
        'stay': r'\ck{H_1}\;\ca{X}\;\cs{C_1}\;=\;\ck{H_2}\;\ca{X}\;\cs{C_2}\;=\;\ck{H_3}\;\ca{X}\;\cs{C_3}\;=\;\dots',
        # D1.G1
        'tries': r'1-(1-w^3)^{n}\ge P\quad\Rightarrow\quad\ca{n}\ge\frac{\log(1-P)}{\log(1-w^3)}',
        'height': r'h(p)=\ct{n}\cdot\cs{p}-\ct{d},\qquad |\ct{n}|=1',
        'refit': r'\min_{\ct{n},\,\ct{d}}\sum_{i\,\in\,\text{inliers}}(\ct{n}\cdot\cs{p_i}-\ct{d})^2',
        'scatter': r'S=\sum_i(\cs{p_i}-\bar p)(\cs{p_i}-\bar p)^{\!\top},\qquad S\,\ct{n}=\lambda_{\min}\,\ct{n},\qquad \ct{d}=\ct{n}\cdot\bar p',
        # D1.G3
        'pointnet': r'\ca{\text{answer}}=\ct{g}\Bigl(\max_{i}\;\ct{h}(\cs{p_i})\Bigr)',
        # D1.G4
        'two': r'\ck{H_i}\,\ca{X}\,\cs{C_i}=\ck{H_j}\,\ca{X}\,\cs{C_j}',
        'axxb': r'\underbrace{\ck{H_j^{-1}H_i}}_{\ck{A}}\;\ca{X}=\ca{X}\;\underbrace{\cs{C_j\,C_i^{-1}}}_{\cs{B}}',
        'rot': r'\ck{R_A}\,\ca{R_X}=\ca{R_X}\,\cs{R_B}\quad\Rightarrow\quad\ck{\alpha}=\ca{R_X}\,\cs{\beta}',
        'trans': r'(\ck{R_A}-I)\,\ca{t_X}=\ca{R_X}\,\cs{t_B}-\ck{t_A}',
        'eth': r'\ck{H_j H_i^{-1}}\;\ca{X}=\ca{X}\;\cs{C_j\,C_i^{-1}},\qquad \ca{X}=\T{\text{base}}{\text{camera}}',
        # D1.G6
        'icp': r'\min_{\ca{R},\,\ca{t}}\sum_i\bigl|\,\ca{R}\,\cs{p_i}+\ca{t}-\ct{q_i}\bigr|^2',
        'svd': r'W=\sum_i(\cs{p_i}-\cs{\bar p})(\ct{q_i}-\ct{\bar q})^{\!\top}=U\,\Sigma\,V^{\!\top}',
        'best': r'\ca{R}=V\begin{pmatrix}1&&\\&1&\\&&\det(VU^{\!\top})\end{pmatrix}U^{\!\top}\qquad \ca{t}=\ct{\bar q}-\ca{R}\,\cs{\bar p}',
        # D1.G7
        'plane': r'\min_{\ca{R},\,\ca{t}}\sum_i\bigl((\ca{R}\,\cs{p_i}+\ca{t}-\ct{q_i})\cdot\ct{n_i}\bigr)^2',
        'small': r'(\cs{p_i}\times\ct{n_i})\cdot\ca{\omega}+\ct{n_i}\cdot\ca{t}=(\ct{q_i}-\cs{p_i})\cdot\ct{n_i}',
        # D1.G8
        'cov': r'J_i=\begin{pmatrix}(\cs{p_i}\times\ct{n_i})^{\!\top}&\ct{n_i}^{\!\top}\end{pmatrix},\qquad \text{Cov}\approx\sigma^2\,(J^{\!\top}J)^{-1}',
        # D1.G9
        'score': r's_{ij}=\frac{\cs{a_i}\cdot\ct{b_j}}{\tau}',
        'loss': r'L=-\frac1{2N}\sum_{i=1}^{N}\left(\log\frac{e^{s_{ii}}}{\sum_j e^{s_{ij}}}+\log\frac{e^{s_{ii}}}{\sum_j e^{s_{ji}}}\right)',
        'sig': r'\text{score}=\frac{1}{1+e^{-(k\,\cs{a}\cdot\ct{b}+c)}}',
    },
    'D1_part1_new_',
)
