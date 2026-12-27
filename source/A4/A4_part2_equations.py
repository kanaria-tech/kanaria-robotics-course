"""All formulas of lecture A4, part 2.   .venv/bin/python A4/A4_part2_equations.py   (needs pdflatex)"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # opening
        'kx': r'\ca{F}=\ct{k}\cdot\cs{x}',
        # A4.5
        'joint': r'\ca{T_{\text{joint}}}=K\cdot\cp{I}\cdot G',
        'sea': r'\ca{T}=\ct{k}\cdot(\theta_{\text{motor}}-\theta_{\text{arm}})',
        # A4.6
        'press': r'\ca{F}=\cs{p}\cdot A',
        'suc': r'\ca{F}=\cs{\Delta p}\cdot A',
        # A4.7
        'grip': r'\ca{F}\;\geq\;\frac{m\,(g+\ct{a})}{2\,\cs{\mu}}',
        # A4.8
        'gru': r'\ca{M}=3\,(n-1)-2\,\ct{j}',
        'g3': r'3\cdot(3-1)-2\cdot 3=\ca{0}',
        'g4': r'3\cdot(4-1)-2\cdot 4=\ca{1}',
        'g5': r'3\cdot(5-1)-2\cdot 5=\ca{2}',
        # A4.G11
        'g11peak': r'\tfrac12\,m\,\ct{v}^2=\frac{\ca{F}^2}{2\,k}\;\;\Rightarrow\;\;\ca{F}=\ct{v}\,\sqrt{k\,m}',
        'g11hit': r'm_{\text{hit}}=m_{\text{foot}}+\frac{m_{\text{rotor}}\,m_{\text{body}}}{m_{\text{rotor}}+m_{\text{body}}}',
        'g11rot': r'm_{\text{rotor}}=\frac{\ca{G}^2 J}{r^2}',
        'g11imf': r'\ck{\xi}=1-\frac{m_{\text{hit}}}{m_{\text{foot}}+m_{\text{body}}}',
        # A4.G12
        'g12': r'm=2\pi r\,l\,t\,\rho\qquad\ca{T}=2\pi r^2\,l\,s\qquad\frac{\ca{T}}{m}=\frac{s}{t\,\rho}\;\ck{r}',
        'g12n': r'\ca{G}=\frac{T_{\text{joint}}}{T}\propto\frac1{\ck{r}}\qquad J_{\text{felt}}=\ca{G}^2J=\text{constant}',
        # A4.G13
        'g13': r'\bigl|\,K\,\cp{I}\,G-\ca{T_{\text{outside}}}\,\bigr|\;\leq\;T_{\text{friction}}',
        # A4.G14
        'g14ode': r'J_{\text{arm}}\,\ddot\theta_{\text{arm}}=\ct{k}\,(\theta_{\text{motor}}-\theta_{\text{arm}})-T_{\text{load}}',
        'g14f': r'f=\frac1{2\pi}\sqrt{\frac{\ct{k}}{J_{\text{arm}}}}',
        'g14zv': r'q=e^{-\pi\zeta/\sqrt{1-\zeta^2}}\qquad A_1=\frac1{1+q}\qquad A_2=\frac{q}{1+q}\qquad t_2=\frac{\pi}{\omega\sqrt{1-\zeta^2}}',
        'g14bw': r'\ca{T_{\text{arm}}}=\frac{T_{\text{motor}}}{\left|1-(f/f_0)^2\right|}\qquad f_0=\frac1{2\pi}\sqrt{\frac{\ct{k}}{G^2J}}',
        # A4.G15
        'g15k': r'k_{\text{oil}}=\frac{B\,A}{h}\qquad k_{\text{air}}=\frac{n\,\cs{p}\,A}{h}',
        'g15v': r'\text{useful share}=\frac{\cs{p_{\text{joint}}}}{\cs{p_{\text{pump}}}}',
        # A4.G16
        'g16': r'\ca{F}=\cs{p}\,\pi r_0^2\left(\frac{3\cos^2\alpha_0}{\sin^2\alpha_0}\,(1-\varepsilon)^2-\frac1{\sin^2\alpha_0}\right)',
        'g16w': r'\ca{F}\,\mathrm{d}L=-\cs{p}\,\mathrm{d}V',
        # A4.G17
        'g17s': r'\ca{F}\geq S\,\frac{m\,(g+\ct{a})}{2\,\cs{\mu}}',
        'g17c': r'\cs{\Delta p}\,A\;\geq\;S\,m\left(g+\frac{\ct{a}}{\mu}\right)',
        # A4.G18
        'g18': r'\ca{F}(t)=F_0+\ct{g_s}\int v_{\text{slip}}\,\mathrm{d}t=F_0+\ct{g_s}\cdot\text{slip}',
        'g18n': r'\text{slip}\;\geq\;\frac{F_{\text{need}}-F_0}{\ct{g_s}}',
        # A4.G19
        'g19': r'\ca{F_2}=\frac{T\,r_2}{d_2}\qquad\ca{F_1}=\frac{T\,r_1-\ca{F_2}\,(d_2+L_1\cos\theta_2)}{d_1}',
        # A4.G20
        'g20': r'\ca{M}=6\,(n-1)-\sum_{\text{joints}}(6-f_i)',
        'g20s': r'6\cdot 13-(5+4+3)\cdot 6=\ca{6}',
        'g20r': r'\ca{M}=\text{unknown speeds}-\mathrm{rank}\,(\ct{A})',
        # A4.G21
        'g21a': r'a\cos\ca{\varphi}+b\cos\beta=d+c\cos\ct{\psi}\qquad a\sin\ca{\varphi}+b\sin\beta=c\sin\ct{\psi}',
        'g21g': r's+l\;\leq\;p+q',
        # A4.G22
        'g22': r'\text{score}=1.6\,\min(\text{share},0.54)-0.35\,\frac{\text{spread of the speed}}{|\text{mean speed}|}-\text{size}',
        # A4.G23
        'g23i': r'\ca{L_i}=\left\|\,\mathbf p+R\,\mathbf b_i-\mathbf a_i\,\right\|\qquad i=1\ldots 6',
        'g23j': r'\dot{\ca{\mathbf L}}=J\begin{bmatrix}\mathbf v\\\boldsymbol\omega\end{bmatrix}\qquad J_i=\begin{bmatrix}\mathbf u_i^{T}&(R\,\mathbf b_i\times\mathbf u_i)^{T}\end{bmatrix}',
        'g23f': r'\begin{bmatrix}\mathbf F\\\mathbf M\end{bmatrix}=J^{T}\,\ca{\mathbf f_{\text{legs}}}',
        'g23t': r'\ca{f}=\frac{W}{2\sin\ct{\alpha}}',
    },
    'A4_part2_eq_',
)
