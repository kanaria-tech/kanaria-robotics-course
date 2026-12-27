"""The equations of A3, part 2. Needs LaTeX, see docs/HOWTO.md. Run: python3 A3/A3_part2_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
render(
    {
        # ---- main part, in the order of the slides
        'nyq': r'\cs{f_{\text{sample}}}>2\,\ca{f_{\text{signal}}}',
        'step': r'\text{step}=\frac{\text{range}}{2^{\,\ca{\text{bits}}}}=\frac{4{,}096\,\text{mm}}{4{,}096}=\ca{1\,\text{mm}}',
        'avg': r'\sigma_{\text{mean}}=\frac{\sigma}{\sqrt{\ca{N}}}=\frac{15\,\text{mm}}{\sqrt{\ca{9}}}=\ck{5\,\text{mm}}',
        'ema': r'\ck{y}\leftarrow \ck{y}+\ca{\alpha}\,(\cs{x}-\ck{y})',
        'del': r'\text{delay}=\frac{\ca{N}-1}{2}\,\Delta t=\frac{\ca{9}-1}{2}\cdot 10\,\text{ms}=\ca{40\,\text{ms}}',
        'calb': r'\ca{b}=\frac{1.03+(-0.99)}{2}=\ca{0.02\,g}',
        'cals': r'\ct{s}=\frac{1.03-(-0.99)}{2}=\ct{1.01}',
        'cal': r'\ck{a}=\frac{\cs{m}-\ca{b}}{\ct{s}}',
        'pin': r'\cs{u}=\ca{f_x}\,\frac{X}{Z}+\ct{c_x}\qquad \cs{v}=\ca{f_y}\,\frac{Y}{Z}+\ct{c_y}',
        'late': r'\text{error}=\ca{v}\cdot\cs{\Delta t}=\ca{0.5\,\tfrac{\text{m}}{\text{s}}}\cdot\cs{0.1\,\text{s}}=5\,\text{cm}',
        'ppm': r'\cs{20\cdot10^{-6}}\cdot 86{,}400\,\text{s}\approx\ca{1.7\,\text{s per day}}',
        'ptpo': r'\ca{\text{offset}}=\frac{(t_2-t_1)-(t_4-t_3)}{2}',
        'ptpd': r'\cs{\text{delay}}=\frac{(t_2-t_1)+(t_4-t_3)}{2}',
        'stop': r'\text{sees at least}=\underbrace{\ca{v}\,t}_{\text{reaction}}+\underbrace{\frac{\ca{v}^2}{2a}}_{\text{braking}}+\,\text{reserve}',
        # ---- Go deeper
        'fold': r'\ca{f_{\text{seen}}}=\bigl\lvert\,\cs{f}-k f_s\,\bigr\rvert,\quad k=\text{round}\!\left(\frac{\cs{f}}{f_s}\right)',
        'butter': r'\lvert H(\cs{f})\rvert=\frac{1}{\sqrt{1+(\cs{f}/f_c)^{2\ca{n}}}}',
        'q12': r'\sigma_{\text{step}}=\frac{\ca{\Delta}}{\sqrt{12}}',
        'qsum': r'\sqrt{\cs{15}^2+\ca{0.29}^2}=15.003\,\text{mm}',
        'alpha': r'\ca{\alpha}=\frac{2}{N+1}',
        'lag': r'\text{lag}=360^\circ\cdot\cs{f}\cdot\ca{d}',
        'neff': r'\sigma_{\text{mean}}\approx\sigma\sqrt{\frac{\ca{T_c}}{N\,\Delta t}}',
        'canc': r'C=\Bigl(47+8s+\Bigl\lfloor\tfrac{34+8s-1}{4}\Bigr\rfloor\Bigr)\,\tau',
        'canw': r'\ca{w}=\cg{B}+\sum_{k\,\text{more urgent}}\left\lceil\frac{\ca{w}+\tau}{T_k}\right\rceil C_k\qquad R=\ca{w}+C',
        'lsm': r'\underbrace{' + b(r'm_1\\ \vdots\\ m_n') + r'}_{\cs{\mathbf m}}=\underbrace{' + b(r'd_1&1\\ \vdots&\vdots\\ d_n&1') + r'}_{A}\,\underbrace{' + b(r's\\ b') + r'}_{\ca{\mathbf p}}+\,\text{noise}',
        'lss': r'\ca{\hat{\mathbf p}}=(A^{\top}A)^{-1}A^{\top}\cs{\mathbf m}',
        'lsc': r'\text{Cov}(\ca{\hat{\mathbf p}})=\sigma^2(A^{\top}A)^{-1}',
        'six': r'\ck{\mathbf a}=\ct{M}\,(\cs{\mathbf m}-\ca{\mathbf b})',
        'sixls': r'\lVert \ct{M}(\cs{\mathbf m_i}-\ca{\mathbf b})\rVert = g\quad\text{for every position } i',
        'repro': r'\min_{\ca{K,\,\mathbf k},\;\ct{R_i,\,\mathbf t_i}}\;\sum_{i}\sum_{j}\bigl\lVert\,\cs{\mathbf u_{ij}}-\pi(\ca{K,\mathbf k},\;\ct{R_i}\mathbf X_j+\ct{\mathbf t_i})\bigr\rVert^2',
        'homo': r'\mathbf h_1^{\top}\ca{B}\,\mathbf h_2=0,\qquad \mathbf h_1^{\top}\ca{B}\,\mathbf h_1=\mathbf h_2^{\top}\ca{B}\,\mathbf h_2,\qquad \ca{B}=K^{-\top}K^{-1}',
        'ext': r'\mathbf p_{\text{camera}}=\ct{R}\,\mathbf p_{\text{laser}}+\ca{\mathbf t}',
        'pxrot': r'\Delta u\approx f\tan\ct{\theta}',
        'pxtra': r'\Delta u\approx f\,\frac{\ca{t}}{Z}',
        'shift': r'\ca{\hat d}=\arg\max_{d}\;\text{corr}\bigl(\cs{\omega_1(t)},\,\ct{\omega_2(t+d)}\bigr)',
        'asym': r'\text{error of the offset}=\frac{\cs{d_{\text{there}}}-\ct{d_{\text{back}}}}{2}',
        'rate': r't_{\text{sensor}}=\ct{(1+r)}\,t_{\text{reference}}+\ca{b}',
        'gumu': r'u=\frac{\ca{a}}{\sqrt{3}}',
        'gumc': r'u_c=\sqrt{\textstyle\sum_i (\ca{c_i}\,\cs{u_i})^2}=8\,\text{mm}',
        'model': r'd=\cs{m}-\ca{b}-\ct{v\,\Delta t}',
    },
    'A3_part2_eq_',
)
