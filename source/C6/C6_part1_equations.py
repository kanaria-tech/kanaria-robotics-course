"""New equations of the lecture C6_1 (older ones: C6_shared_equations.py).    .venv/bin/python C6/C6_part1_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- main slides
        'flags2': r'2^{\,\ca{5}}=32\qquad 2^{\,\ca{10}}=1{,}024',
        'residual': r'r=\ca{\omega_{\text{wheels}}}-\ct{\omega_{\text{gyro}}}',
        'chain5': r'\ca{0.99}\times 0.99\times 0.99\times 0.99\times 0.99=0.951',
        # ---- C6.G2
        'minv': r'v=\min(\ct{v_{\text{path}}},\;\cs{v_{\text{check}}},\;\ca{v_{\text{bumper}}})',
        'scale': r'(v,\omega)\;\rightarrow\;\ca{\lambda}\,(v,\omega),\qquad \ca{\lambda}=\min\Bigl(1,\,\frac{v_{\max}}{|v|}\Bigr)\ \text{for }v\neq 0',
        # ---- C6.G3
        'tree': r'\mathcal{T}=\{\,\ca{f},\;\ct{r},\;\Delta t\,\}\qquad x_{k+1}=\ca{f}(x_k)\qquad \ct{r}(x)\in\{\text{R},\text{S},\text{F}\}',
        'seq': r'\text{Sequence:}\quad f_0,r_0=\begin{cases}f_2,\,r_2 & \text{if } r_1(x)=\text{S}\\ f_1,\,r_1 & \text{otherwise}\end{cases}',
        'fal': r'\text{Fallback:}\quad f_0,r_0=\begin{cases}f_2,\,r_2 & \text{if } r_1(x)=\text{F}\\ f_1,\,r_1 & \text{otherwise}\end{cases}',
        # ---- C6.G7
        'bound': r'L_{\max}\;\le\;\sum_i\,(\cp{T_i}+\cs{C_i})',
        'meanL': r'\bar{L}=\sum_i\Bigl(\frac{\cp{T_i}}{2}+\cs{\bar{C}_i}\Bigr)',
        # ---- C6.G8
        'person': r'S=\underbrace{v\,t+\frac{v^2}{2a}}_{\text{robot}}\;+\;\underbrace{\ca{w}\,\Bigl(t+\frac{v}{a}\Bigr)}_{\text{person}}',
        # ---- C6.G9
        'lost': r'T_{\text{false}}=\frac{1}{f\,(1-\ca{p})\,\ca{p}^{\,k}}',
        'false': r'P(|n|>\ca{h})=2\,\bigl(1-\Phi(\ca{h}/\sigma)\bigr)',
        'cusum': r'g_k=\max(0,\;g_{k-1}+r_k-\cs{\kappa}),\qquad \text{alarm if } g_k>\ca{H}',
        # ---- C6.G10
        'retry': r"p'=1-(1-p)\,(1-\ca{q})\qquad P=(p')^{\,n}",
        'fleet': r'W=\frac{N}{X}-Z-S\;\ge\;\max(0,\;N\,S-Z-S)',
    },
    'C6_part1_eq_',
)
