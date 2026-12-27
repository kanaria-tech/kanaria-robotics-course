"""Equations of lecture C4, part 1, as pictures. Output: equations/C4_part1_eq_<name>.png
python3 C4/C4_part1_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- C4.1
        'percent': r'p=\frac{1}{1+e^{-\cs{L}}}\qquad \cs{L}=\ln\frac{p}{1-p}',  # "From points to per cent"
        # ---- C4.2
        'oned': r'(\cs{x_1}-1.1)^2+(\cs{x_2}-\cs{x_1}-1.1)^2+\Bigl(\frac{\cs{x_2}-2.0}{0.1}\Bigr)^2',  # "The smallest SLAM"
        # ---- C4.3
        'tf': r'T_{\text{map}\to\text{robot}}=\cs{T_{\text{map}\to\text{odom}}}\cdot\ca{T_{\text{odom}\to\text{robot}}}',  # C4.G7, book
        # ---- C4.4
        'cost': r'\text{cost}(d)=252\;e^{-\ct{k}\,(d-\ca{r})}',  # "Two settings", C4.G8, book
        # ---- Go deeper
        'g1bayes': r'\underbrace{\ln\frac{p(m\mid z_{1:t})}{1-p(m\mid z_{1:t})}}_{\cs{L_t}}=\cs{L_{t-1}}+\underbrace{\ln\frac{p(m\mid z_t)}{1-p(m\mid z_t)}}_{\ca{\text{points of this scan}}}-\underbrace{\ln\frac{p(m)}{1-p(m)}}_{\text{start: }0}',
        'g1count': r'p\approx\frac{\ca{\text{hits}}}{\text{hits}+\text{passes}}>\ct{0.1}\;\Rightarrow\;\text{wall}',
        'g3cost': r'\min_{\cs{T}}\ \sum_i\Big(\ca{n_i}^{\top}\big(\cs{T}p_i-q_i\big)\Big)^2',
        'g3step': r'\Big(\sum_i w_i J_i^{\top}J_i\Big)\,\cs{\Delta}=-\sum_i w_i J_i^{\top}e_i\qquad J_i=\begin{pmatrix}n_i^{\top} & n_i^{\top}S\,(Rp_i)\end{pmatrix}',
        'g3s': r'S=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}',
        'g4err': r'e_{ij}=\begin{pmatrix}R_i^{\top}(\cs{t_j}-\cs{t_i})-\ca{t_{ij}}\\[2pt] \cs{\theta_j}-\cs{\theta_i}-\ca{\theta_{ij}}\end{pmatrix}\qquad \min_{\cs{x}}\ \sum_{(i,j)}e_{ij}^{\top}\,\ct{\Omega_{ij}}\,e_{ij}',
        'g4normal': r'\underbrace{\Big(\sum J^{\top}\ct{\Omega}J\Big)}_{H}\,\cs{\Delta x}=-\underbrace{\sum J^{\top}\ct{\Omega}\,e}_{b}\qquad \cs{x}\leftarrow\cs{x}+\cs{\Delta x}',
        'g5chi': r'\ca{\chi^2}=e^{\top}\big(\ct{J\,P\,J^{\top}}+\Omega^{-1}\big)^{-1}e\;<\;7.8',
        'g5rob': r'\text{Huber: }w=\min\!\Big(1,\frac{1}{\ca{s}}\Big)\qquad \text{Cauchy: }w=\frac{1}{1+\ca{s}^2}',
        'g6bayes': r'p(\cs{x_t}\mid z_{1:t},u_{1:t})\;\propto\;\ca{p(z_t\mid\cs{x_t})}\int \ct{p(\cs{x_t}\mid x_{t-1},u_t)}\,p(x_{t-1}\mid\cdot)\,dx_{t-1}',
        'g6weight': r'w\;\propto\;\exp\Big(-\frac{\ct{a}}{2}\sum_{b}\frac{\min(\ca{d_b},\,0.8)^2}{0.2^2}\Big)',
        'g6neff': r'N_{\text{eff}}=\frac{1}{\sum_i w_i^2}',
        'g6kld': r'N=\frac{k-1}{2\varepsilon}\Big(1-\frac{2}{9(k-1)}+\sqrt{\frac{2}{9(k-1)}}\;z_{1-\delta}\Big)^3',
        'g7inv': r'\cs{T_{\text{map}\to\text{odom}}}=T_{\text{map}\to\text{robot}}\cdot\ca{T_{\text{odom}\to\text{robot}}}^{-1}',
    },
    'C4_part1_eq_',
)
