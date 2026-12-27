"""All equations of deck B2_2 -> pictures B2_part2_eq_<key>
Run (TeX path first, see docs/HOWTO.md): .venv/bin/python B2/B2_part2_equations.py
Sign convention: F = force of the hand on its surroundings, F_ext = -F = force on the hand.
F_cmd = force that the program orders at the hand; weight and speed forces of the arm are added separately (at rest F = F_cmd).
F_tot = all that the motors do, seen at the hand: F_cmd + mu + p."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

V = r'\mathbf '
render(
    {
        # main part
        'fk': r'\ca{F}=\ct{k}\cdot\cs{e}=20{,}000\,\tfrac{\text{N}}{\text{m}}\cdot 0.01\,\text{m}=\ca{200\,\text{N}}',  # B2.3 stiffness
        'imp': r'\ca{F_{\text{cmd}}}=\ct{k}\,(\cs{x_{\text{goal}}}-x)\;-\;\ct{d}\,v',  # B2.3 virtual spring
        'far': r'\ca{F}=500\,\tfrac{\text{N}}{\text{m}}\cdot 0.030\,\text{m}=\ca{15\,\text{N}}',  # B2.3 soft spring stretched far
        'vs': r'\ca{v}\;=\;-\,\ct{\lambda}\;L^{+}\,\cs{(s-s^{*})}',  # B2.7
        'sq': r'\ca{F}=\frac{\ct{k}}{2}\cdot\cs{e}=\frac{200\,\text{N/mm}}{2}\cdot 1\,\text{mm}=\ca{100\,\text{N}}',  # B2.8
        'roll': r'\ca{\varphi}=\frac{\cs{40\,\text{mm}}}{\ct{10\,\text{mm}}}=4\,\text{rad}\approx\ca{229^{\circ}}',  # B2.8
        # G12 signs
        'wrench': r'\ca{\mathbf F}=\begin{bmatrix}\ca{\mathbf f}\\\ca{\mathbf m}\end{bmatrix}\qquad\ct{\boldsymbol\tau}=J^{T}\ca{\mathbf F}',
        'power': r'\ct{\boldsymbol\tau}^{T}\dot{\mathbf q}=\ca{\mathbf F}^{T}\mathbf v=\ca{\mathbf F}^{T}J\,\dot{\mathbf q}',
        'hold': r'\ct{\boldsymbol\tau}=\mathbf g(\mathbf q)+J^{T}\ca{\mathbf F}=\mathbf g(\mathbf q)-J^{T}\cg{\mathbf F_{\text{ext}}}',
        # G13 impedance
        'impclosed': r'\Lambda\,\ddot{\mathbf e}+\ct{D}\,\dot{\mathbf e}+\ct{K}\,\mathbf e=\cg{\mathbf F_{\text{ext}}}\qquad\mathbf e=\mathbf x-\cs{\mathbf x_{\text{goal}}}',
        'implaw': r'\ct{\boldsymbol\tau}=J^{T}\!\left(-\ct{K}\,\mathbf e-\ct{D}\,\dot{\mathbf e}\right)+\mathbf c+\mathbf g',
        'impdamp': r'\ct{d}=2\,\zeta\sqrt{m\,\ct{k}}=2\cdot 0.7\sqrt{5\cdot 500}=\ct{70\,\tfrac{\text{Ns}}{\text{m}}}',
        'impori': r'\ca{\mathbf m_{\text{cmd}}}=K_r\,\theta\,\hat{\mathbf u}-D_r\,\boldsymbol\omega',
        # G14 operational space
        'lam': r'\ct{\Lambda}=\left(J\,M^{-1}J^{T}\right)^{-1}',
        'opdyn': r'\ct{\Lambda}\,\ddot{\mathbf x}+\boldsymbol\mu+\mathbf p=\ca{\mathbf F_{\text{tot}}}+\cg{\mathbf F_{\text{ext}}}',
        'opctl': r'\ca{\mathbf F_{\text{tot}}}=\underbrace{\hat{\ct{\Lambda}}\,\cs{\mathbf a_{\text{ref}}}}_{\textstyle\ca{\mathbf F_{\text{cmd}}}}+\hat{\boldsymbol\mu}+\hat{\mathbf p}',
        'effm': r'\ca{m_{\mathbf u}}=\frac{1}{\mathbf u^{T}\,\ct{\Lambda}^{-1}\,\mathbf u}',
        # G15 passivity
        'energy': r'V=\tfrac12\,m\,v^2+\tfrac12\,\ct{k}\,e^2',
        'denergy': r'\dot V=\cg{F_{\text{ext}}}\,v-\ct{d}\,v^2\;\le\;\cg{F_{\text{ext}}}\,v',
        'passive': r'\int_0^{T}\!\cg{F_{\text{ext}}}\,v\;dt\;\ge\;V(T)-V(0)\;\ge\;-V(0)',
        # G16 delay
        'delay1': r'\dot e=-\ct{K}\,e(t-\ca{\tau})\qquad\text{stable for}\qquad\ct{K}\,\ca{\tau}<\tfrac{\pi}{2}',
        'delay2': r'\ct{K_{\max}}=\frac{\omega}{\sin\omega\ca{\tau}}\,,\qquad\tan\omega\ca{\tau}=\frac{1}{\cs{T}\,\omega}',
        'delay3': r'0<\ct{g}<2\sin\frac{\pi}{2\,(2\ca{n}+1)}',
        'colgate': r'b>\frac{\ct{k}\,\ca{T}}{2}+|\ct{d}|',
        # G17 admittance
        'adm': r'M_v\,\dot{\mathbf v}_{\text{cmd}}+D_v\,\mathbf v_{\text{cmd}}=\cg{\mathbf F_{\text{ext}}}',
        'admlim': r'\ca{k_{\max}}=\frac{D_v\,(M_v+D_v\,\cs{T})}{M_v\,\cs{T}}',
        # G18 null space
        'null': r'\ct{\boldsymbol\tau}=J^{T}\ca{\mathbf F_{\text{cmd}}}+N\,\cs{\boldsymbol\tau_0}',
        'nstat': r'N_{\text{static}}=I-J^{T}\!\left(J^{T}\right)^{+}',
        'ndyn': r'N_{\text{dyn}}=I-J^{T}\bar J^{T}\!,\quad\bar J=M^{-1}J^{T}\Lambda',
        # G19 hybrid
        'hybrid': r'\ca{\mathbf F_{\text{cmd}}}=S\,\ca{\mathbf F_{\text{force}}}+(I-S)\,\ct{\mathbf F_{\text{motion}}}',
        'sel': r'S=\operatorname{diag}(0,0,\ca{1},0,0,0)',
        # G20 teleoperation
        'wave': r'\cs{u}=\frac{b\,\dot x+F}{\sqrt{2b}}\qquad\ca{w}=\frac{b\,\dot x-F}{\sqrt{2b}}',
        'wavep': r'F\,\dot x=\tfrac12\,\cs{u}^2-\tfrac12\,\ca{w}^2',
        'waves': r'k_{\text{line}}=\frac{b}{\ca{\tau}}=\frac{20}{0.05}=400\,\tfrac{\text{N}}{\text{m}}',
        # G21 visual servoing
        'lmat': r'\begin{bmatrix}\dot x\\\dot y\end{bmatrix}=\begin{bmatrix}-\frac1Z&0&\frac xZ&xy&-(1+x^2)&y\\[1mm]0&-\frac1Z&\frac yZ&1+y^2&-xy&-x\end{bmatrix}\ca{\mathbf v}',
        'vsconv': r'\dot{\mathbf e}=-\ct{\lambda}\,L\,\hat L^{+}\,\cs{\mathbf e}',
        'vsfar': r'\ca{Z_{\max}}=\frac{Z^{*}}{\cos(\theta/2)}',
        'pbvs': r'\ca{\mathbf v}=-\ct{\lambda}\,R^{T}\cs{\mathbf t}\,,\qquad\ca{\boldsymbol\omega}=-\ct{\lambda}\,\cs{\theta\,\hat{\mathbf u}}',
        # G22 two arms
        'grasp': r'\mathbf w=G\,\mathbf f\qquad\mathbf f=G^{+}\mathbf w+\ca{\mathbf f_{\text{int}}}\,,\quad G\,\ca{\mathbf f_{\text{int}}}=0',
        'grasp1': r'\mathbf w=\begin{bmatrix}1&1\end{bmatrix}\begin{bmatrix}f_1\\f_2\end{bmatrix}\qquad\ca{f_{\text{int}}}=\tfrac12\,(f_1-f_2)',
        # G23 synergies
        'pca': r'\mathbf q\approx\bar{\mathbf q}+\cs{a_1}\,\mathbf s_1+\ca{a_2}\,\mathbf s_2',
        # G24 standard
        'iso': r'v_{\max}=\frac{\ca{F_{\max}}}{\sqrt{\mu\,\ct{k}}}\qquad\frac1\mu=\frac{1}{m_{\text{body}}}+\frac{1}{m_{\text{robot}}}',
        # G25 success rate
        'rate': r'\hat p\;\pm\;1.96\,\sqrt{\frac{\hat p\,(1-\hat p)}{\cs{n}}}',
        'wilson': r'\frac{\hat p+\frac{z^2}{2n}\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}\,,\quad z=1.96',
    },
    'B2_part2_eq_',
)
