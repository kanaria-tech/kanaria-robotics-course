"""Equations of lecture C3, part 1, as pictures. Output: equations/C3_part1_eq_<name>.png
python3 C3/C3_part1_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- C3.1
        'size': r'\cs{\text{distance}}=\frac{\ct{f}\cdot\text{size}}{\ca{\text{pixels}}}',  # "One number describes the lens", "A known size is a ruler"
        'back': r'X=\frac{(\ca{u}-c_x)\,\cs{Z}}{f}\qquad Y=\frac{(\ca{v}-c_y)\,\cs{Z}}{f}',  # C3.G1, book
        'side': r'\cx{X}=\frac{\ca{\text{pixels}}\cdot\cs{Z}}{\ct{f}}=\frac{\ca{37}\cdot\cs{0.74\,\text{m}}}{\ct{554}}=\cx{0.05\,\text{m}}',  # "If you know the distance, the way back is easy"
        'floor': r'\cs{\text{distance}}=\frac{\ct{h}\cdot f}{\ca{\text{pixels under the horizon}}}',  # "The floor is a free ruler"
        'st': r'\cs{Z}=\frac{f\,b}{\ca{d}}=\frac{554\cdot 0.12\,\text{m}}{\ca{91}}=\cs{0.73\,\text{m}}',  # "One best place, or none"
        # ---- C3.7
        'tau': r'\cs{\text{time left}}\approx\frac{\ca{\text{size}}}{\ca{\text{growth per second}}}',  # "Time left before the crash"
        # ---- C3.5
        'iou': r'\text{IoU}=\frac{\ck{\text{common area}}}{\text{area of both together}}',  # "When is a box good enough?"
        'boxes': r'80^2+40^2+20^2=\ca{8{,}400}',  # "8,400 guesses in one look"
        'iouname': r'\text{IoU of a name}=\frac{\ck{\text{both}}}{\ck{\text{both}}+\ca{\text{only in one}}}=\frac{\ck{2}}{\ck{2}+\ca{3}}=0.40',  # "How good is a mask? Count for each name"
        # ---- exercise
        'dockf': r'\ct{F}=\frac{160}{\tan 30^\circ}=\ \text{?}',  # "From pixels to metres in the exercise"
        # ---- Go deeper
        'g1proj': r'u=\ct{f_x}\,x_d+\ct{c_x}\qquad v=\ct{f_y}\,y_d+\ct{c_y}',
        'g1dist': r'\begin{aligned}x_d&=x\,(1+\ca{k_1}r^2+\ca{k_2}r^4)+2\ca{p_1}xy+\ca{p_2}(r^2+2x^2)\\ y_d&=y\,(1+\ca{k_1}r^2+\ca{k_2}r^4)+\ca{p_1}(r^2+2y^2)+2\ca{p_2}xy\end{aligned}',
        'g1cal': r'\min_{K,\,d,\,R_i,\,t_i}\ \sum_i\sum_j\big\|\,\ca{u_{ij}}-\pi(K,d,\,R_i P_j+t_i)\big\|^2',
        'g2m': r'M=\frac1n\sum_{\text{window}}\begin{pmatrix}I_x^2&I_xI_y\\ I_xI_y&I_y^2\end{pmatrix}',
        'g2r': r'R=\det M-k\,(\operatorname{tr}M)^2=\lambda_1\lambda_2-k(\lambda_1+\lambda_2)^2',
        'g2lk': r'M\,\ca{d}=-\frac1n\sum_{\text{window}}\begin{pmatrix}I_x\\ I_y\end{pmatrix}I_t',
        'g4e': r"\tilde x'^{\top}E\,\tilde x=0\qquad E=[t]_\times R",
        'g4f': r"F=K'^{-\top}E\,K^{-1}",
        'g4t': r"\cs{Z}=\frac{t_x-\ca{x'}\,t_z}{\ca{x'}\,r_3\tilde x-r_1\tilde x}",  # r_1 and r_3 are rows of R, so they need no transpose sign
        'g4h': r"H=K'\Big(R+\frac{t\,n^{\top}}{d}\Big)K^{-1}",
        'g5z': r'\cs{|\delta Z|}\approx\frac{Z^2}{f\,b}\;\ca{|\delta d|}',
        'g6min': r'\min_{R,\,t}\ \sum_i\big\|\,\ca{u_i}-\pi\big(K(R\,P_i+t)\big)\big\|^2',
        'g6n': r'N=\left\lceil\frac{\ln(1-p)}{\ln(1-w^{\,n})}\right\rceil',
        'g7f': r'\begin{aligned}\dot x&=\cs{\frac{-v_x+x\,v_z}{Z}}+\ct{xy\,\omega_x-(1+x^2)\,\omega_y+y\,\omega_z}\\ \dot y&=\cs{\frac{-v_y+y\,v_z}{Z}}+\ct{(1+y^2)\,\omega_x-xy\,\omega_y-x\,\omega_z}\end{aligned}',
        'g7tau': r'w=\frac{fW}{Z},\quad \dot w=\frac{w\,v}{Z}\ \Rightarrow\ \frac{w}{\dot w}=\cs{\frac{Z}{v}}',
        'g8l': r'L=\frac{1}{\max(1,N)}\Big(\cs{5}\sum_{\text{pos}}L_{\text{IoU}}+\sum_{\text{pos}}L_{\text{class}}+\sum_{\text{all}}L_{\text{object}}\Big)',
        'g9p': r'\text{precision}=\frac{\ck{TP}}{\ck{TP}+\ca{FP}}\qquad \text{recall}=\frac{\ck{TP}}{\ck{TP}+FN}',
        'g9ap': r'AP=\frac{1}{101}\sum_{r\in\{0,\,0.01,\dots,1\}}\max_{r^{*}\ge r}\,p(r^{*})',
        'g9c': r'\text{threshold}=\frac{\ca{C_{\text{false alarm}}}}{\ca{C_{\text{false alarm}}}+C_{\text{miss}}}',
        'g10s': r'\min_{\ct{s},\,\ct{t}}\ \sum_i\Big(\ct{s}\,d_i+\ct{t}-\frac{1}{\cs{Z_i}}\Big)^2',
        # C3.G20: p_i = share that the network gives to the right name of pixel i; g_i = 1 where the name is true, else 0
        'g20ce': r'L_{\text{names}}=-\frac{\sum_i \ca{w_i}\,\ln \ct{p_i}}{\sum_i \ca{w_i}}',
        'g20dice': r'L_{\text{overlap}}=1-\frac{2\sum_i \ct{p_i}\,\cs{g_i}}{\sum_i \ct{p_i}^2+\sum_i \cs{g_i}^2}',
    },
    'C3_part1_eq_',
)
