"""All equations of D2, part 2 (deck and Go deeper). Pictures: equations/D2_part2_eq_<name>.png

    python3 D2/D2_part2_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- main slides
        'grow': r'\ck{0.99}^{\,\ca{200}}=\ca{0.13}',
        'add': r'\text{noisy movement}=\sqrt{\ck{a}}\;\cs{\text{movement of the teacher}}+\sqrt{1-\ck{a}}\;\ca{\text{noise}}',
        'data': r'500\cdot 4\cdot(640\cdot 480\cdot 3)\,\text{bytes}\approx\ca{1.8\,\text{GB}}',
        # ---- D2.G15
        'G15_bc': r'J(\ca{\text{copy}})\;\le\;J(\cs{\text{teacher}})+\ck{\varepsilon}\,T^2',
        'G15_dagger': r'J(\ca{\text{copy}})\;\le\;J(\cs{\text{teacher}})+u\,\ck{\varepsilon_N}\,T+O(1)',
        'G15_why': r'\mathbb{E}[\text{lost}]=\sum_{t=1}^{T}\underbrace{(1-\ck{\varepsilon})^{t-1}\,\ck{\varepsilon}}_{\text{first mistake at }t}\cdot\underbrace{(T-t+1)}_{\text{steps lost}}\;\le\;\tfrac12\,\ck{\varepsilon}\,T(T+1)',
        # ---- D2.G16
        'G16_maxent': r'P(\text{way})=\frac{1}{Z}\,e^{-\text{cost}(\text{way})},\qquad\text{cost}(\text{way})=\ck{w_1}\,(\text{fields})+\ck{w_2}\,(\text{mud fields})',
        'G16_grad': r'\frac{\partial}{\partial\ck{w_i}}\ln P(\text{ways of the teacher})\;\propto\;\ca{\text{expected count}_i(\ck{w})}-\cs{\text{count}_i\text{ of the teacher}}',
        # ---- D2.G17
        'G17_loss': r'L=\bigl|\,\cs{a_{t:t+k}}-\ca{\hat a_{t:t+k}}\bigr|+\beta\;D_{\text{KL}}\bigl(q(z\,|\,\cs{a_{t:t+k}},\text{joints})\,\big\|\,\mathcal{N}(0,I)\bigr)',
        'G17_ens': r'\ca{a_t}=\frac{\sum_i w_i\,\hat a_t^{(i)}}{\sum_i w_i},\qquad w_i=e^{-m\,i}\quad(i=0:\text{ the oldest answer})',
        # ---- D2.G18
        'G18_noise': r'x_k=\sqrt{\bar\alpha_k}\;\cs{x_0}+\sqrt{1-\bar\alpha_k}\;\ca{\varepsilon},\qquad\ca{\varepsilon}\sim\mathcal{N}(0,I),\qquad\bar\alpha_k=\prod_{j\le k}(1-\beta_j)',
        'G18_loss': r'L(w)=\mathbb{E}_{k,\,\cs{x_0},\,\ca{\varepsilon}}\;\bigl\|\,\ca{\varepsilon}-\ct{\varepsilon_w}(x_k,\,k,\,\ck{o})\,\bigr\|^2',
        'G18_step': r'x_{k-1}=\frac{1}{\sqrt{1-\beta_k}}\left(x_k-\frac{\beta_k}{\sqrt{1-\bar\alpha_k}}\;\ct{\varepsilon_w}(x_k,k,\ck{o})\right)+\sqrt{\beta_k}\;\ca{z},\qquad\ca{z}\sim\mathcal{N}(0,I)',
        'G18_ddim': r'\hat x_0=\frac{x_k-\sqrt{1-\bar\alpha_k}\;\ct{\varepsilon_w}}{\sqrt{\bar\alpha_k}},\qquad x_j=\sqrt{\bar\alpha_j}\;\hat x_0+\sqrt{1-\bar\alpha_j}\;\ct{\varepsilon_w}\qquad(j<k)',
        # ---- D2.G20
        'G20_law': r'\text{gap}=1-\text{score}\;\approx\;\ck{b}\cdot(\text{number of places})^{-\ca{c}}',
        # ---- D2.G21
        'G21_rel': r'\ca{T_{\text{rel}}(t)}=\cs{T(t_0)}^{-1}\;T(t),\qquad t=t_0,\dots,t_0+k',
        # ---- D2.G23
        'G23_n': r'\ca{n}\approx(1.96+0.84)^2\;\frac{\ck{p}(1-\ck{p})+\ct{q}(1-\ct{q})}{(\ck{p}-\ct{q})^2}',
        # ---- D2.G24
        'G24_var': r'\text{variance of the counted rate}=\underbrace{\ck{\sigma^2}}_{\text{trainings differ}}+\underbrace{\frac{\bar p(1-\bar p)-\ck{\sigma^2}}{\ca{n}}}_{\text{few tests}}',
    },
    'D2_part2_eq_',
)
