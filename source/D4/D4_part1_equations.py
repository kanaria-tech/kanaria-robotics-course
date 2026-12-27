import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # D4_part1_eq_tok: D4, part 1, topic D4.1
        'tok': r'\text{tokens per second}\;\le\;\frac{\cs{\text{memory speed}}}{\ct{\text{size of the model}}}',
        # D4_part1_eq_tokn: D4, part 1, topic D4.1
        'tokn': r'\frac{\cs{102\ \text{GB/s}}}{\ct{3.5\ \text{GB}}}=\ca{29\ \text{tokens per second at most}}',
        # D4_part1_eq_q: D4, part 1, topic D4.2
        'q': r'\cs{q}=\operatorname{round}\!\left(\frac{\ct{w}}{\ca{s}}\right)\qquad\ct{w}\approx\ca{s}\cdot\cs{q}',
        # D4_part1_eq_s: D4, part 1, topic D4.2
        's': r'\ca{s}=\frac{\text{largest }|w|}{2^{\,\text{bits}-1}-1}=\frac{1.27}{127}=\ca{0.01}',
        # D4_part1_eq_dot: D4, part 1, topic D4.2
        'dot': r'\sum_i w_i x_i\;\approx\;\ca{s_w s_x}\sum_i \cs{q_{w,i}}\,\cs{q_{x,i}}',
        # D4_part1_eq_dotn: D4, part 1, topic D4.2
        'dotn': r'\ca{0.01\cdot 0.00787}\cdot(\cs{62\cdot127-127\cdot64-5\cdot25+31\cdot102-88\cdot13})=\ca{0.0000787}\cdot\cs{1639}=0.129',
        # D4_part1_eq_u: D4, part 1, topic D4.4
        'u': r'\frac{\ca{1}}{5}+\frac{\cp{2}}{10}+\frac{\cs{14}}{40}=\ca{0.20}+\cp{0.20}+\cs{0.35}=0.75\;\le\;3\left(2^{1/3}-1\right)=0.7797\ldots',
        # D4_part1_eq_r: D4, part 1, topic D4.4
        'r': r'\cs{R}=\cs{14}+\left\lceil\frac{\cs{R}}{5}\right\rceil\cdot\ca{1}+\left\lceil\frac{\cs{R}}{10}\right\rceil\cdot\cp{2}',
        # ---- Go deeper
        # D4_part1_eq_roof: D4.G1
        'roof': r'\text{speed}\;\le\;\min\!\left(\ct{P_{\text{peak}}},\ \cs{B}\cdot \ca{I}\right)',
        # D4_part1_eq_grid: D4.G1
        'grid': r'\eta=\frac{K\,n^3}{n^2\,(K n+2n-2)}\qquad K=1:\ 36\%\qquad K=100:\ 98\%',
        # D4_part1_eq_affine: D4.G2
        'affine': r'\cs{q}=\operatorname{clip}\!\left(\operatorname{round}\!\left(\frac{\ct{w}}{\ca{s}}\right)+z,\ q_{\min},\ q_{\max}\right)\qquad \ct{\hat w}=\ca{s}\,(\cs{q}-z)',
        # D4_part1_eq_noise: D4.G2
        'noise': r'\text{SNR}=10\log_{10}\frac{12\,\sigma_w^2}{\ca{s}^2}\;\approx\;6.02\,b+4.77-20\log_{10}\frac{w_{\max}}{\sigma_w}\ \text{dB}',
        # D4_part1_eq_int: D4.G2
        'int': r'\cs{q_y}=\operatorname{clip}\!\Big(z_y+\operatorname{round}\!\Big(\ca{M}\Big(\sum_i\cs{q_{w,i}}\,\cs{q_{x,i}}-z_x\sum_i\cs{q_{w,i}}+q_b\Big)\Big)\Big),\quad \ca{M}=\frac{\ca{s_w s_x}}{\ca{s_y}}\approx M_0\,2^{-31-k}',
        # D4_part1_eq_clip: D4.G3
        'clip': r'\cp{c}^{*}=\arg\min_{\cp{c}}\ \underbrace{\sum_{x\ \text{outside the ruler}}\left(x-\hat x\right)^2}_{\text{cut off}}\;+\;\underbrace{\sum_{x\ \text{inside}}\left(x-\hat x\right)^2}_{\text{rounded}}',
        # D4_part1_eq_equal: D4.G3
        'equal': r"\ct{W_1'}=S^{-1}\ct{W_1},\quad b_1'=S^{-1}b_1,\quad \ct{W_2'}=\ct{W_2}S,\qquad S_{i}=\frac{1}{r_{2,i}}\sqrt{r_{1,i}\,r_{2,i}}",
        # D4_part1_eq_ste: D4.G4
        'ste': r'\frac{\partial L}{\partial \ct{w}}\;\approx\;\frac{\partial L}{\partial \ct{\hat w}}\cdot\begin{cases}1 & |\ct{w}|\le \ca{s}\,q_{\max}\\ 0 & \text{otherwise}\end{cases}',
        # D4_part1_eq_kv: D4.G5
        'kv': r'\text{bytes for each token}=2\cdot \underbrace{32}_{\text{layers}}\cdot\underbrace{4{,}096}_{\text{width}}\cdot\underbrace{2}_{\text{bytes}}=524{,}288',
        # D4_part1_eq_kd: D4.G6
        'kd': r'L=(1-\alpha)\,H(y,\ \ct{p^{S}})+\alpha\,T^2\,\mathrm{KL}\!\left(\cs{p^{T}_{\tau=T}}\,\big\|\,\ct{p^{S}_{\tau=T}}\right),\qquad p_{\tau,i}=\frac{e^{z_i/\tau}}{\sum_j e^{z_j/\tau}}',
        # D4_part1_eq_ll: D4.G8
        'll': r'\sum_{i=1}^{n}\frac{C_i}{T_i}\;\le\;n\left(2^{1/n}-1\right)\;\xrightarrow{\,n\to\infty\,}\;\ln 2=0.693',
        # D4_part1_eq_rta: D4.G8
        'rta': r'\cs{R_i}=C_i+\ca{B_i}+\sum_{j\in hp(i)}\left\lceil\frac{\cs{R_i}}{T_j}\right\rceil C_j',
        # D4_part1_eq_edf: D4.G8
        'edf': r'\sum_{i=1}^{n}\frac{C_i}{T_i}\;\le\;1',
    },
    'D4_part1_eq_',
)
