"""The formulas of the slides of C0.    PATH with TeX first, then  .venv/bin/python C0/C0_equations.py
Colours: teal = what comes in from the camera, violet = what is calculated, orange = what is chosen or decided."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C0']
import start  # noqa: E402,F401
from eq import render  # noqa: E402

render(
    {
        # C0.G1
        'g1_sum': r'\ct{g}(x,y)=\sum_{i=-1}^{1}\,\sum_{j=-1}^{1}\ca{w_{ij}}\;\cs{f}(x+i,\,y+j)',
        'g1_split': r'\frac{1}{16}\begin{pmatrix}1&2&1\\2&4&2\\1&2&1\end{pmatrix}=\frac14\begin{pmatrix}1\\2\\1\end{pmatrix}\cdot\frac14\begin{pmatrix}1&2&1\end{pmatrix}',
        'g1_noise': r'\ct{\sigma_{\text{after}}}=\cs{\sigma}\,\sqrt{\textstyle\sum\ca{w_{ij}}^{2}}',
        # C0.G2
        'g2_parts': r'\cs{\sigma^2}=\underbrace{w_0\sigma_0^2+w_1\sigma_1^2}_{\text{within}}+\underbrace{w_0w_1(\cs{\mu_1}-\cs{\mu_0})^2}_{\text{between}}',
        'g2_best': r'\ca{T}=\arg\max_{T}\;w_0(T)\,w_1(T)\,\bigl(\mu_1(T)-\mu_0(T)\bigr)^2',
        # C0.G3
        'g3_size': r'\ct{m}=\sqrt{\cs{g_x}^2+\cs{g_y}^2},\qquad \ct{\alpha}=\operatorname{atan2}(\cs{g_y},\cs{g_x})',
        # C0.G4
        'g4_sets': r'\cs{A}\ominus\ca{B}=\{z\mid \ca{B_z}\subseteq\cs{A}\},\qquad \cs{A}\oplus\ca{B}=\{z\mid \ca{B_z}\cap\cs{A}\neq\varnothing\}',
        'g4_open': r'\cs{A}\circ\ca{B}=(\cs{A}\ominus\ca{B})\oplus\ca{B}\ \subseteq\ \cs{A}\ \subseteq\ (\cs{A}\oplus\ca{B})\ominus\ca{B}=\cs{A}\bullet\ca{B}',
        'g4_same': r'(\cs{A}\circ\ca{B})\circ\ca{B}=\cs{A}\circ\ca{B}',
        # C0.G5
        'g5_spread': r'\ct{xx}=\frac1n\sum(\cs{x}-\bar x)^2,\quad \ct{yy}=\frac1n\sum(\cs{y}-\bar y)^2,\quad \ct{xy}=\frac1n\sum(\cs{x}-\bar x)(\cs{y}-\bar y)',
        'g5_angle': r'\tan 2\ca{\theta}=\frac{2\,\ct{xy}}{\ct{xx}-\ct{yy}}',
        'g5_length': r'\begin{gathered}\lambda_{1,2}=\frac{\ct{xx}+\ct{yy}\pm\sqrt{(\ct{xx}-\ct{yy})^2+4\,\ct{xy}^2}}{2}\\ \ca{\text{length}}=4\sqrt{\lambda_1},\qquad \ca{\text{width}}=4\sqrt{\lambda_2}\end{gathered}',
        # C0.G6
        'g6_line': r'\ca{d}=\cs{x}\cos\ca{\theta}+\cs{y}\sin\ca{\theta}',
        'g6_circle': r'(\ca{a},\ca{b})=(\cs{x},\cs{y})+r\,\frac{(g_x,\,g_y)}{\sqrt{g_x^2+g_y^2}}',
        # C0.G7
        'g7_score': r'\ct{s}=\frac{\sum(\cs{f}-\bar f)(\ca{t}-\bar t)}{\sqrt{\sum(\cs{f}-\bar f)^2\;\sum(\ca{t}-\bar t)^2}}\ \in\ [-1,1]',
        # C0.G8
        'g8_hsv': r'\ct{V}=\max,\qquad \ct{S}=\frac{\max-\min}{\max},\qquad \ct{H}=60^\circ\cdot\frac{\cs{G}-\cs{B}}{\max-\min}\ \ \text{if red is the largest}',
        # C0.G9
        'g9_lens': r'\ca{f}=\frac{\text{sensor}\cdot\text{distance}}{\text{field}+\text{sensor}}=\frac{5\cdot 400}{192+5}\approx 10\ \text{mm}',
        'g9_smear': r'\text{smear}=\cs{v}\cdot\ca{t}=0.4\,\tfrac{\text{m}}{\text{s}}\cdot 4\ \text{ms}=1.6\ \text{mm}',
        # C0.G10
        'g10_guard': r'\ca{\text{acceptance limit}}=\text{tolerance limit}+\ca{w},\qquad \ca{w}=2\,\cs{u}=2\cdot 6.8\ \text{mm}^2=13.6\ \text{mm}^2',
        # C0.G11
        'g11_hat': r'\ct{h}=(\cs{f}\bullet\ca{B})-\cs{f}',
    },
    'C0_eq_',
)
