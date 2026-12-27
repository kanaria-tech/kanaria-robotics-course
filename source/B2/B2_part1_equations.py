import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

# all equations of deck B2_1; the name after B2_part1_eq_ is the key
render(
    {
        # main part
        'tau': r'\ca{\tau}=\cs{m}\,g\,\ct{r}=5\cdot 9.81\cdot 0.80\approx\ca{39\,\text{Nm}}',  # B2.1 payload
        'chain': r'\T{\text{base}}{\text{block}}=\T{\text{base}}{\ct{\text{hand}}}\;\cdot\;\T{\ct{\text{hand}}}{\cs{\text{camera}}}\;\cdot\;\T{\cs{\text{camera}}}{\text{block}}',  # B2.4 chain
        'rss': r'\sqrt{\cs{3}^2+\ct{2}^2}\approx\ca{3.6\,\text{mm}}',  # B2.4 errors
        'pow': r'0.98^{\ca{8}}\approx\ca{0.85}',  # B2.4 failures
        'retry': r'1-\ca{0.15}\cdot\ca{0.15}\approx\ck{0.98}',  # B2.4 second attempt
        'oee': r'\cs{0.90}\cdot\ct{0.95}\cdot\ck{0.98}=0.8379\approx\ca{0.84}',  # B2.6 OEE
        'takt': r'\frac{27\,000\,\text{s}}{9\,000\ \text{parts}}=\ca{3.0\,\text{s per part}}',  # B2.6 takt
        # Go deeper
        'wrist': r'\ca{\mathbf p_w}=\mathbf p-d_6\,\mathbf R\,\hat{\mathbf z}',  # G1
        'deltaleg': r'(x-\ca{L\cos\theta})^2+y^2+(z-\ca{L\sin\theta})^2=\ell^2',  # G2
        'deltak': r'K=\frac{x^2+y^2+z^2+L^2-\ell^2}{2L}',  # G2
        'deltasol': r'\ca{\theta}=\operatorname{atan2}(z,x)+\arccos\frac{K}{\sqrt{x^2+z^2}}',  # G2
        'deltaacc': r'\ca{a_{\max}}=5.77\,\frac{D}{T^2}=5.77\cdot\frac{0.305}{0.15^2}\approx\ca{78\,\tfrac{\text{m}}{\text{s}^2}}\approx\ca{8\,g}',  # G2
        'taudyn': r'\ca{\tau_i}=\underbrace{g\sum_{k}m_k\,r_{ik}}_{\text{hold}}+\underbrace{\textstyle\sum_j M_{ij}\,\ddot q_j}_{\text{accelerate}}',  # G3
        'inertia': r'I_{\text{bar}}=\frac{m\,l^2}{12}\qquad I_{\text{cube}}=\frac{m\,a^2}{6}',  # G3
        'ap': r'\ca{AP}=\left|\bar{\mathbf p}-\mathbf p_c\right|',  # G4
        'rp': r'\ct{RP}=\bar l+3\,S_l,\quad l_i=\left|\mathbf p_i-\bar{\mathbf p}\right|',  # G4
        'tcp': r'\mathbf R_i\,\ca{\mathbf t}+\mathbf p_i=\ct{\mathbf c}\quad\Rightarrow\quad(\mathbf R_i-\mathbf R_j)\,\ca{\mathbf t}=\mathbf p_j-\mathbf p_i',  # G4
        'capsule': r'\ca{d}=\min_{s,u\in[0,1]}\left|\mathbf a(s)-\mathbf b(u)\right|-r_a-r_b',  # G5
        'step': r'\ca{\Delta x}\le\sum_i r_i\,\left|\Delta q_i\right|',  # G5
        'path': r'\dot{\mathbf q}=\mathbf q^{\prime}(s)\,\ca{\dot s}\qquad\ddot{\mathbf q}=\mathbf q^{\prime}(s)\,\ca{\ddot s}+\mathbf q^{\prime\prime}(s)\,\ca{\dot s^2}',  # G7
        'ray': r'P=1-e^{-\frac{\cs{t}^2}{2\ca{\sigma}^2}}',  # G9
        'dep': r'P_k=1-f\left(c+(1-c)\,f^{\,k-1}\right)',  # G9
        'three': r'(1-\ca{f})^{n}=0.05\quad\Rightarrow\quad\ca{f}\approx\frac{3}{n}',  # G9
        'trap': r'T=\begin{cases}\dfrac{D}{v}+\dfrac{v}{a}&D\ge v^2/a\\[2mm]2\sqrt{D/a}&D<v^2/a\end{cases}',  # G10
        'amdahl': r'T_{\text{new}}=\frac{T_{\text{part}}}{\ca{k}}+(T-T_{\text{part}})',  # G10
        'oeedef': r'\text{OEE}=\frac{\ck{\text{good parts}}\cdot\text{ideal cycle time}}{\text{planned time}}',  # G10
        'scan': r'\ca{t_{\max}}\approx t_{\text{input}}+2\,t_{\text{cycle}}+t_{\text{output}}',  # G11
    },
    'B2_part1_eq_',
)
