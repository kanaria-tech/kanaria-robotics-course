"""Equations of lecture C4, part 2, as pictures. Output: equations/C4_part2_eq_<name>.png
python3 C4/C4_part2_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- C4.5
        'dist': r'\text{depth}=\frac{f\cdot\cs{\text{step}}}{\ca{\text{shift}}}=\frac{600\cdot\cs{1\,\text{m}}}{\ca{120}}=5\,\text{m}',  # "Two pictures, one point"
        'unit': r'\tfrac12\cdot\ct{0.5}\cdot\cs{2}^2=1\,\text{m}\qquad\Rightarrow\qquad\frac{1\,\text{m}}{\ca{4\text{ units}}}=25\,\text{cm per unit}',  # "One push gives the metre"
        'ba': r'\min_{\cs{\text{cameras}},\,\ct{\text{points}}}\;\sum\bigl(\ca{\text{seen pixel}}-\text{calculated pixel}\bigr)^2',  # "Move cameras and points together"
        # ---- C4.6
        'bend': r'180^\circ/\text{s}\cdot 0.1\,\text{s}=18^\circ=0.314\,\text{rad}\qquad 4\,\text{m}\cdot 0.314=\ca{1.26\,\text{m}}',  # "A scan is not a photo"
        # ---- C4.7
        'avg': r'\text{new}=\frac{\ct{3}\cdot\cs{4\,\text{cm}}+\ca{8\,\text{cm}}}{\ct{3}+1}=5\,\text{cm}',  # "Average, and the noise becomes small"
        # ---- C4.8
        'cos': r'\text{similarity}=\frac{\cs{3}\cdot\ca{4}+\cs{4}\cdot\ca{3}}{5\cdot 5}=0.96',  # "How similar are two arrows?"
        # ---- C4.9
        'rms': r'\sqrt{\frac{10^2+20^2+20^2}{3}}=\ca{17\,\text{cm}}',  # "Square, average, root"
        # ---- Go deeper
        'g11cost': r'\min_{\cs{T_i},\,\ct{X_k}}\ \sum_{(i,k)}\rho\Big(\frac{\lVert\,\ca{z_{ik}}-\pi(\cs{T_i}\,\ct{X_k})\,\rVert^2}{\sigma^2}\Big)',
        'g11schur': r'\begin{pmatrix}\cs{B}&\ca{E}\\ \ca{E}^{\top}&\ct{C}\end{pmatrix}\begin{pmatrix}\Delta_{\text{cam}}\\ \Delta_{\text{pt}}\end{pmatrix}=\begin{pmatrix}b_1\\ b_2\end{pmatrix}\;\Rightarrow\;\big(\cs{B}-\ca{E}\,\ct{C}^{-1}\ca{E}^{\top}\big)\,\Delta_{\text{cam}}=b_1-\ca{E}\,\ct{C}^{-1}b_2',
        'g12tfidf': r'v_i=\cs{\frac{n_i}{n}}\cdot\ca{\ln\frac{N}{N_i}}\qquad \text{similarity}=\frac{v\cdot w}{\lVert v\rVert\,\lVert w\rVert}',
        'g13cost': r'\min_{x}\ \underbrace{\lVert r_0\rVert^2}_{\text{older pictures}}+\sum_{i}\ct{\lVert r_{i,i+1}\rVert^2_{\Sigma_{i,i+1}}}+\sum_{(i,k)}\cs{\rho\big(\lVert r_{ik}\rVert^2_{\Sigma_{ik}}\big)}',
        'g13pre': r'\Delta R=\prod_k\text{Exp}\big((\omega_k-b_g)\,dt\big)\qquad \Delta v=\sum_k\Delta R_k\,(a_k-b_a)\,dt\qquad \Delta p=\sum_k\big(\Delta v_k\,dt+\tfrac12\Delta R_k(a_k-b_a)\,dt^2\big)',
        'g13bias': r'\Delta p(b+\ca{\delta b})\approx\Delta p(b)+\cs{\frac{\partial\Delta p}{\partial b}}\,\ca{\delta b}',
        'g14state': r'\underbrace{p,\,v}_{\text{add}}\,,\ \underbrace{R}_{\text{turn}}\,,\ \underbrace{b_g,\,b_a}_{\text{add}}\qquad \ca{\delta x}=(\ca{\delta p,\,\delta v,\,\delta\theta,\,\delta b_g,\,\delta b_a})\in\mathbb{R}^{15}\qquad R=\hat R\;\text{Exp}(\ca{\delta\theta})',
        'g14kf': r'P\leftarrow F P F^{\top}+Q\qquad K=P H^{\top}\big(H P H^{\top}+V\big)^{-1}\qquad \ca{\delta x}=K\,\big(z-h(\hat x)\big)\qquad P\leftarrow(I-KH)P',
        'g15push': r'\ct{a_{\text{sensor}}}(t)=\cs{s}\cdot a_{\text{camera}}(t)+\ca{b}',
        'g15two': r'\cs{s}=\frac{\ct{a_{\text{sensor}}}(t_2)-\ct{a_{\text{sensor}}}(t_1)}{a_{\text{camera}}(t_2)-a_{\text{camera}}(t_1)}',
        'g16pp': r'\sum_i\lVert \cs{T}p_i-q_i\rVert^2',
        'g16pl': r'\sum_i\big(\ca{n_i}^{\top}(\cs{T}p_i-q_i)\big)^2',
        'g16gi': r'\sum_i d_i^{\top}\big(\ct{C_i^q}+\cs{R}\,\ct{C_i^p}\,\cs{R}^{\top}\big)^{-1}d_i',
        'g17mat': r'A=\sum_i \ca{n_i}\,\ca{n_i}^{\top}=V\begin{pmatrix}\lambda_1&\\&\lambda_2\end{pmatrix}V^{\top}\qquad \text{doubt in direction }j\approx\frac{\sigma}{\sqrt{\lambda_j}}',
        'g17proj': r'\cs{\Delta}=\sum_{\lambda_j>\ct{\text{limit}}}v_j\,v_j^{\top}\,\Delta_{\text{laser}}\;+\sum_{\lambda_j\le\ct{\text{limit}}}v_j\,v_j^{\top}\,\ca{\Delta_{\text{wheels}}}',
        'g18gain': r'K=P H^{\top}\big(\underbrace{H P H^{\top}+R}_{\text{1,000}\,\times\,\text{1,000}}\big)^{-1}\;=\;\big(\underbrace{\cs{H^{\top}R^{-1}H+P^{-1}}}_{24\,\times\,24}\big)^{-1}H^{\top}R^{-1}',
        'g19w': r'D\leftarrow\frac{W D+\cs{w}\,\ca{d}}{W+\cs{w}}\qquad W\leftarrow\min(W+\cs{w},\,\ct{W_{\max}})',
        'g20sig': r'\Sigma=\cs{R}\,\ct{S\,S^{\top}}\cs{R}^{\top}\qquad \Sigma_{\text{picture}}=J\,W\,\Sigma\,W^{\top}J^{\top}',
        'g20c': r'C=\sum_i \cs{c_i}\,\ca{\alpha_i}\prod_{j<i}(1-\ca{\alpha_j})\qquad L=0.8\,L_1+0.2\,L_{\text{D-SSIM}}',
        'g21share': r'\text{share of sentence }j=\frac{e^{\,\cs{a}\cdot\ca{b_j}/\ct{\tau}}}{\sum_{k}e^{\,\cs{a}\cdot\ca{b_k}/\ct{\tau}}}',
        'g22spl': r'\text{SPL}=\frac1N\sum_{i=1}^{N}\cs{S_i}\,\frac{\ell_i}{\max(\ca{p_i},\,\ell_i)}',
        'g22ci': r'\hat p\pm 1.96\sqrt{\frac{\hat p\,(1-\hat p)}{n}}',
        'g23fit': r'\min_{\cs{R},\,\cs{t},\,\ct{s}}\ \sum_i\lVert\,p_i-(\ct{s}\,\cs{R}\,\hat p_i+\cs{t})\,\rVert^2\qquad \cs{R}=U\,\text{diag}(1,1,\det UV^{\top})\,V^{\top}',
        'g23rpe': r'E_i=\big(Q_i^{-1}Q_{i+\ct{\Delta}}\big)^{-1}\big(P_i^{-1}P_{i+\ct{\Delta}}\big)\qquad \text{RPE}=\sqrt{\frac1m\sum_i\lVert\text{trans}(E_i)\rVert^2}',
        'g24rot': r'\Sigma_{\text{map}}=R\,\Sigma_{\text{robot}}\,R^{\top}',
        'g24num': r'\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}\ca{0.04}&0\\0&\cs{0.0025}\end{pmatrix}\begin{pmatrix}0&1\\-1&0\end{pmatrix}=\begin{pmatrix}\cs{0.0025}&0\\0&\ca{0.04}\end{pmatrix}',
    },
    'C4_part2_eq_',
)
