"""Equations of B1, part 1, that were added for the main slides and for Go deeper.

    .venv/bin/python B1/B1_part1_equations.py
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
render(
    {
        # main slides
        'two': r'\cs{v}=\frac{\ca{v_R}+\ca{v_L}}{2}\qquad \ct{\omega}=\frac{\ca{v_R}-\ca{v_L}}{b}',
        'carnum': r'R=\frac{L}{\tan\ca{\delta}}=\frac{2.7\,\text{m}}{\tan 35^\circ}=\ct{3.9\,\text{m}}',
        'inv2': r'\ca{v_L}=\cs{v}-\tfrac{1}{2}\ct{\omega}\,b\qquad \ca{v_R}=\cs{v}+\tfrac{1}{2}\ct{\omega}\,b',
        'bend': r'\ca{v}=\sqrt{a\,R}=\sqrt{0.5\cdot 0.3}=\ca{0.39\,\tfrac{\text{m}}{\text{s}}}',
        # B1.G1 wheel equations
        'lever': r'\begin{bmatrix}\cs{v_x}-\ct{\omega}\,p_y\\ \cs{v_y}+\ct{\omega}\,p_x\end{bmatrix}',
        'roll': r'\cos\beta\,(\cs{v_x}-\ct{\omega}p_y)+\sin\beta\,(\cs{v_y}+\ct{\omega}p_x)=r\,\ca{\dot\varphi}',
        'slide': r'-\sin\beta\,(\cs{v_x}-\ct{\omega}p_y)+\cos\beta\,(\cs{v_y}+\ct{\omega}p_x)=\ca{0}',
        'general': r'\cos(\beta+\gamma)\,(\cs{v_x}-\ct{\omega}p_y)+\sin(\beta+\gamma)\,(\cs{v_y}+\ct{\omega}p_x)=r\,\ca{\dot\varphi}\cos\gamma',
        'stack': r'\underbrace{' + b(r'1&0&-\tfrac{b}{2}\\ 1&0&\tfrac{b}{2}\\ 0&1&0') + r'}_{A}' + b(r'\cs{v_x}\\ \cs{v_y}\\ \ct{\omega}') + '=' + b(r'r\,\ca{\dot\varphi_L}\\ r\,\ca{\dot\varphi_R}\\ 0'),
        'lsq': r'\hat{\xi}=(A^{\!\top}\!A)^{-1}A^{\!\top}\ca{w}',
        # B1.G2
        'dm': r'\ct{\delta_m}=3-\operatorname{rank}\,C\qquad \ca{\delta_s}=\operatorname{rank}\,C_s',
        'fields': r'g_1=' + b(r'\cos\theta\\ \sin\theta\\ 0') + r'\qquad g_2=' + b(r'0\\0\\1') + r'\qquad [g_1,g_2]=' + b(r'\ca{\sin\theta}\\ \ca{-\cos\theta}\\ 0'),
        'gain4': r'\text{shift}=a\,\sin\varphi',
        # B1.G3
        'omni3': b(r'\ca{w_1}\\ \ca{w_2}\\ \ca{w_3}') + '=' + b(r'-1&0&d\\ \tfrac12&-0.87&d\\ \tfrac12&0.87&d') + b(r'\cs{v_x}\\ \cs{v_y}\\ \ct{\omega}'),
        'fight': r'\ca{w_{FL}}+\ca{w_{FR}}=\ca{w_{RL}}+\ca{w_{RR}}',
        # B1.G4
        'cov': r'P\leftarrow F\,P\,F^{\!\top}+G\,Q\,G^{\!\top}',
        'FG': r'F=' + b(r'1&0&-d\sin\bar\theta\\ 0&1&d\cos\bar\theta\\ 0&0&1') + r'\qquad Q=' + b(r'k^2|d_L|&0\\0&k^2|d_R|'),
        'grow': r'\sigma_\theta=\frac{\sqrt2\,k}{b}\,\sqrt{s}\qquad \sigma_y=\frac{\sqrt2\,k}{b}\,\sqrt{\frac{s^3}{3}}',
        'arc': r"x'=x+R\,(\sin(\theta+\Delta\theta)-\sin\theta)\qquad y'=y-R\,(\cos(\theta+\Delta\theta)-\cos\theta)",
        # B1.G5
        'alpha': r'\ct{\alpha}=\frac{(x_{R}+x_{L})+(y_{R}-y_{L})}{-8\,D}\qquad \ca{\beta}=\frac{(x_{R}-x_{L})+(y_{R}+y_{L})}{-8\,D}',
        'ebed': r'\ct{E_b}=\frac{\pi/2}{\pi/2-\ct{\alpha}}\qquad \ca{E_d}=\frac{D+b\,\sin(\ca{\beta}/2)}{D-b\,\sin(\ca{\beta}/2)}',
        'corr': r'c_L=\frac{2}{\ca{E_d}+1}\qquad c_R=\frac{2}{1/\ca{E_d}+1}\qquad b_{\text{new}}=\ct{E_b}\,b',
        'reg': r'\theta_N-\theta_0=\ca{\tfrac{r_R}{b}}\sum\Delta\varphi_R-\ca{\tfrac{r_L}{b}}\sum\Delta\varphi_L',
        # B1.G6
        'slipr': r'\ca{s}=\frac{r\,\omega-v_x}{\max(|r\,\omega|,\,|v_x|)}\qquad \ct{\alpha}=-\arctan\frac{v_y}{|v_x|}',
        'tyre': r'\mu(s)=D\,\sin\!\left(C\,\arctan(B\,s)\right)',
        'skid': r'\ct{\omega}=\frac{\ca{v_R}-\ca{v_L}}{\chi\,b}\qquad \chi=\frac{90^\circ}{60^\circ}=1.5',
        # B1.G7
        'ppd1': r'x^2+(y-R)^2=R^2\;\Rightarrow\; x^2+y^2=2Ry\;\Rightarrow\;\ca{\kappa}=\frac1R=\frac{2\,\cs{y}}{\ct{L}^2}',
        'pplin': r'\ddot y+\frac{2v}{\ct{L}}\,\dot y+\frac{2v^2}{\ct{L}^2}\,y=0',
        'ppdamp': r'\omega_n=\sqrt2\,\frac{v}{\ct{L}}\qquad \zeta=\frac{1}{\sqrt2}=0.71',
        'ppchar': r's^2+\left(\frac{2v}{\ct{L}}\,s+\frac{2v^2}{\ct{L}^2}\right)e^{-\ca{\tau} s}=0',
        'pplim': r'\ct{L}>1.92\;v\,\ca{\tau}',
        # B1.G8
        'stde': r'\dot e=-v\,\sin(\ca{\delta}-\ct{\psi})',
        'stsol': r'\dot e=-\frac{k\,e}{\sqrt{1+(k\,e/v)^2}}\qquad e(t)\approx e_0\,e^{-k\,t}\;\text{ for small }e',
        # B1.G9
        'prof': r'\ca{v_i}=\min\!\left(v_{\max},\;\sqrt{\tfrac{a_{\text{side}}}{|\kappa_i|}},\;\sqrt{v_{i+1}^2+2\,a_{\text{brake}}\,\Delta s},\;\sqrt{v_{i-1}^2+2\,a_{\text{gas}}\,\Delta s}\right)',
        # B1.G10
        'mw': r'\ct{w_i}=\frac{e^{-(\ca{S_i}-\ca{S_{\min}})/\lambda}}{\sum_j e^{-(\ca{S_j}-\ca{S_{\min}})/\lambda}}\qquad u_t\leftarrow \sum_i \ct{w_i}\,(u_t+\epsilon_{i,t})',
        'mc': r'\ca{S_i}=\sum_{t}\Big(\text{cost}(x_{i,t+1})+\lambda\,u_t^{\!\top}\Sigma^{-1}\epsilon_{i,t}\Big)',
        'neff': r'n_{\text{eff}}=\frac{1}{\sum_i \ct{w_i}^2}',
    },
    'B1_part1_eq_',
)
