"""Equations of deck C3_2 and of the chapter.  Colours: teal = measured, violet = guess, orange = result.
export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"; .venv/bin/python C3/C3_part2_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

t = r'\text{%s}'
render(
    {
        # ── C3.2
        'root': r'\sqrt{100}\cdot 1\,\text{cm}=\cs{10\,\text{cm}}',
        'syst': r'100\cdot 0.3\,\text{cm}=\ca{30\,\text{cm}}',
        'bayes': r'P(\text{door}\mid\ca{\text{alarm}})=\frac{0.8\cdot 0.2}{0.8\cdot 0.2+0.1\cdot 0.8}=\ca{67\%}',
        'cells': r'200\cdot 200\cdot 72=\ca{2.9\,\text{million}}',
        # ── C3.3
        'five': r'\frac{\ct{2.00}+4\cdot\cs{2.12}}{5}=\ca{2.10\,\text{m}}',
        'fivesig': r'\frac{10\,\text{cm}}{\sqrt{5}}=\ca{4.5\,\text{cm}}',
        'twonum': r'\ct{2.00}+0.8\cdot(\cs{2.12}-\ct{2.00})=\ca{2.10\,\text{m}}',
        'upd': r'\ca{\text{better}}=\ct{\text{guess}}+K\,(\cs{\text{measured}}-\ct{\text{guess}})',
        'K': r'K=\frac{\ct{\sigma_{\text{guess}}}^2}{\ct{\sigma_{\text{guess}}}^2+\cs{\sigma_{\text{sensor}}}^2}',
        'gate': r'(\cs{\text{measured}}-\ct{\text{expected}})^2>3^2\,S\;\Rightarrow\;\ca{\text{ignore}}',
        # ── C3.8, C3.9
        'cv': r'\ct{\text{place in }t\text{ seconds}}=\text{place now}+\ca{\text{speed}}\cdot t',
        'spr': r'(\ct{x_1}-1.0)^2+(\ct{x_2}-\ct{x_1}-1.0)^2+(\ct{x_2}-2.3)^2',
        'ls': r'\text{loss}(x)=\sum_{k}\frac{(\cs{\text{measured}_k}-\ct{\text{expected}_k(x)})^2}{\sigma_k^2}',
        # ── Go deeper: C3.G11
        'g11pred': r'\ct{\overline{\mathrm{bel}}(x_t)}=\int p(x_t\mid u_t,x_{t-1})\;\mathrm{bel}(x_{t-1})\,dx_{t-1}',
        'g11corr': r'\ca{\mathrm{bel}(x_t)}=\eta\;\cs{p(z_t\mid x_t)}\;\ct{\overline{\mathrm{bel}}(x_t)}',
        'g11mot': r"\begin{aligned}\theta'&=\theta+\hat\delta_1\\x'&=x+\hat d\cos\theta',\quad y'=y+\hat d\sin\theta'\\\theta''&=\theta'+\hat\delta_2\end{aligned}",
        'g11beam': r'\cs{p(z\mid x)}=w_1\,\mathcal{N}(z;z^*,\sigma^2)+w_2\,p_{\text{short}}(z)+w_3\,p_{\max}(z)+\frac{w_4}{z_{\max}}',
        # ── C3.G12
        'g12prod': r'\ct{e^{-\frac{(x-a)^2}{2A}}}\cdot\cs{e^{-\frac{(x-z)^2}{2R}}}\;\propto\;\ca{e^{-\frac{(x-m)^2}{2P}}}',
        'g12res': r'\frac{1}{\ca{P}}=\frac{1}{\ct{A}}+\frac{1}{\cs{R}}\qquad \ca{m}=\ct{a}+\frac{\ct{A}}{\ct{A}+\cs{R}}\,(\cs{z}-\ct{a})',
        'g12moveP': r"\begin{aligned}x'-\bar x'&=F\,(x-\bar x)+w\\P'&=E\big[(x'-\bar x')(x'-\bar x')^T\big]=F P F^T+Q\end{aligned}",
        'g12joseph': r'\ca{P^+}=(I-KH)\,\ct{P}\,(I-KH)^T+K\cs{R}K^T',
        'g12opt': r'\frac{\partial\,\mathrm{tr}\,P^+}{\partial K}=0\;\Rightarrow\;K=\ct{P}H^T(H\ct{P}H^T+\cs{R})^{-1}',
        'kfp': r'\ct{x}\leftarrow F\,x\qquad \ct{P}\leftarrow F P F^{T}+Q',
        'kfu': r'K=P H^{T}S^{-1},\quad S=H P H^{T}+\cs{R}\qquad \ca{x}\leftarrow x+K\,(\cs{z}-Hx)\qquad \ca{P}\leftarrow(I-KH)\,P',
        # ── C3.G13
        'g13def': r'Y=P^{-1}\qquad y=P^{-1}x',
        'g13upd': r'Y\leftarrow Y+H^T\cs{R}^{-1}H\qquad y\leftarrow y+H^T\cs{R}^{-1}\cs{z}',
        'g13num': r'\frac{1}{\ct{0.10}^2}+\frac{1}{\cs{0.05}^2}=\ct{100}+\cs{400}=500\;\Rightarrow\;\ca{\sigma}=\frac{1}{\sqrt{500}}=4.5\,\text{cm}',
        # ── C3.G14
        'g14ekf': r'x\leftarrow f(x,u)\qquad P\leftarrow F P F^T+Q\qquad F=\frac{\partial f}{\partial x}',
        'g14F': r'F=\begin{pmatrix}1&0&-d\sin\theta_m\\0&1&d\cos\theta_m\\0&0&1\end{pmatrix}\qquad H=\begin{pmatrix}\dfrac{x-b_x}{r}&\dfrac{y-b_y}{r}&0\end{pmatrix}',
        'g14ukf': r'\chi_0=\bar x,\qquad \chi_i=\bar x\pm\sqrt{n+\kappa}\,\big(\sqrt{P}\,\big)_i,\qquad w_0=\frac{\kappa}{n+\kappa},\quad w_i=\frac{1}{2(n+\kappa)}',
        'g14ukf2': r'\bar y=\sum_i w_i\,f(\chi_i)\qquad P_y=\sum_i w_i\,(f(\chi_i)-\bar y)(f(\chi_i)-\bar y)^T',
        # ── C3.G15
        'g15nees': r'\text{NEES}=(x_{\text{true}}-\ca{x})^T\,\ca{P}^{-1}\,(x_{\text{true}}-\ca{x})',
        'g15nis': r'\text{NIS}=\nu^T S^{-1}\nu,\qquad \nu=\cs{z}-H\ct{x},\quad S=H\ct{P}H^T+\cs{R}',
        # ── C3.G16
        'g16ci': r'\ca{P}^{-1}=\omega P_a^{-1}+(1-\omega)P_b^{-1}\qquad \ca{P}^{-1}\ca{x}=\omega P_a^{-1}x_a+(1-\omega)P_b^{-1}x_b',
        # ── C3.G17
        'g17w': r'w_i\;\propto\;w_i^{\text{old}}\cdot\cs{p(z\mid x_i)}\qquad\qquad N_{\text{eff}}=\frac{1}{\sum_i w_i^2}',
        # ── C3.G18
        'g18maha': r'd^2=\nu^T S^{-1}\nu\;<\;9.21',
        'g18mota': r'\text{MOTA}=1-\frac{\text{missed}+\text{ghosts}+\text{exchanges}}{\text{real people}}',
        'g18idf': r'\text{IDF1}=\frac{2\cdot\text{right names}}{\text{real people}+\text{reported people}}',
        # ── C3.G19
        'g19map': r'X^*=\arg\min_X\sum_k\big\|h_k(X)-\cs{z_k}\big\|^2_{\Sigma_k}\qquad\qquad \|r\|^2_{\Sigma}=r^T\Sigma^{-1}r',
        'g19gn': r'(J^T W J)\,\Delta=-J^T W r\qquad X\leftarrow X+\Delta',
        # ── C3.G21
        'g21ncc': r's=\frac{\sum_i(\ct{a_i}-\bar a)(\cs{b_i}-\bar b)}{\sqrt{\sum_i(\ct{a_i}-\bar a)^2\;\sum_i(\cs{b_i}-\bar b)^2}}',
        'g21mosse': r'\ct{H^{*}}=\frac{\sum_k G_k\odot \cs{F_k^{*}}}{\sum_k \cs{F_k}\odot \cs{F_k^{*}}}\qquad\qquad \ca{g}=\mathcal{F}^{-1}\big(\cs{F}\odot \ct{H^{*}}\big)',
        'g21psr': r'\text{PSR}=\frac{\ca{g_{\max}}-\mu}{\sigma}',
    },
    'C3_part2_eq_',
)
