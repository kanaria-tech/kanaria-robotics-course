import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
render(
    {
        # A2_part2_eq_eom: first edition, topic A2.4
        'eom': r'\ct{M(q)\,\ddot q}\;+\;\cs{C(q,\dot q)\,\dot q}\;+\;\ck{g(q)}\;=\;\ca{\tau}\;-\;\cg{\tau_{\text{friction}}}\;+\;\cp{J^{\mathsf T}F}',
        # A2_part2_eq_fma: not on a slide
        'fma': r'I\,\ddot q=\tau-b\,\dot q-m\,g\,c\,\cos q',
        # A2_part2_eq_gcomp: first edition, topic A2.4
        'gcomp': r'\ca{\tau}=\ck{g(q)}',
        # A2_part2_eq_trap: first edition, topic A2.10
        'trap': r'T=\frac{D}{v}+\frac{v}{a}=\frac{1}{0.5}+\frac{0.5}{1}=2.5\;\text{s}',
        # A2_part2_eq_mj: first edition, topic A2.10
        'mj': r's(\sigma)=10\,\sigma^3-15\,\sigma^4+6\,\sigma^5,\qquad \sigma=t/T',
        # A2_part2_eq_p: first edition, topic A2.5
        'p': r'\tau=\ca{K_p}\,(q_{\text{target}}-q)',
        # A2_part2_eq_sag: first edition, topic A2.5
        'sag': r'\ca{K_p}\,e=m\,g\,c\,\cos e\qquad\Rightarrow\qquad e\approx\frac{m\,g\,c}{\ca{K_p}}',
        # A2_part2_eq_pd: not on a slide
        'pd': r'\tau=\ca{K_p}\,e-\ct{K_d}\,\dot q',
        # A2_part2_eq_crit: first edition, topic A2.5
        'crit': r'\ct{K_d}=2\sqrt{I\,\ca{K_p}}=2\sqrt{0.128\cdot 20}=3.2',
        # A2_part2_eq_pid: first edition, topic A2.5
        'pid': r'\tau=\ca{K_p}\,e+\cs{K_i}\!\int\! e\,dt-\ct{K_d}\,\dot q',
        # A2_part2_eq_ff: first edition, topic A2.6
        'ff': r'\ca{\tau}=\underbrace{M\ddot q_d+C\dot q_d+g(q_d)}_{\text{what the motion needs}}+\underbrace{K_p\,e+K_d\,\dot e}_{\text{what went wrong}}',
        # A2_part2_eq_state: first edition, topic A2.9
        'state': r'x=' + b(r'p\\\theta\\\dot p\\\dot\theta') + r'\qquad\dot x=A\,x+B\,u',
        # A2_part2_eq_lin: first edition, topic A2.9
        'lin': r'\dot x=' + b(r'0&0&1&0\\0&0&0&1\\0&-1.96&0&0\\0&\ca{23.5}&0&0') + r'x+' + b(r'0\\0\\1\\-2') + r'u',
        # A2_part2_eq_lqrJ: first edition, topic A2.9
        'lqrJ': r'J=\int_0^\infty\bigl(x^{\mathsf T}\ct{Q}\,x+u^{\mathsf T}\ca{R}\,u\bigr)\,dt\qquad\Rightarrow\qquad u=-K\,x',
        # A2_part2_eq_K: not on a slide
        'K': r'u=-\bigl(\,-31.6\;\;\;-96.4\;\;\;-23.6\;\;\;-21.4\,\bigr)\,x',
        # A2_part2_eq_mpc: first edition, topic A2.9
        'mpc': r'\min_{u_0\ldots u_{N-1}}\sum_{k=0}^{N-1}\ell(x_k,u_k)\quad\text{with}\quad x_{k+1}=f(x_k,u_k),\;\;u_{\min}\le u_k\le u_{\max}',
        # A2_part2_eq_bell: first edition, topic A2.9
        'bell': r'V(x)=\min_u\bigl[\,\text{cost}(x,u)+V(\text{next }x)\,\bigr]',
        # A2_part2_eq_hb: first edition, topic A2.5
        'hb': r'm\,\ddot x+c\,\dot x=-\nabla f(x)',
        'hb2': r'\Delta x_{k+1}=\beta\,\Delta x_k-\alpha\,\nabla f(x_k),\qquad \beta=1-\frac{c\,h}{m},\qquad \alpha=\frac{h^2}{m}',
        # ---- added with the second edition; the letter is the Go deeper item
        # main part
        'saglong': r'\ca{K_p}\cdot e=\cg{\text{weight torque}}\quad\Rightarrow\quad e=\frac{\cg{3.53}}{\ca{20}}=0.177\ \text{rad}\approx 10^\circ',
        'three': r'\tau=\ca{K_p\,e}\;+\;\cs{K_i\,S}\;-\;\ct{K_d\,\dot q}',
        # A2.G11
        'lagr': r'\frac{d}{dt}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}=\tau_{\text{motor}}-\tau_{\text{friction}},\qquad L=T-V',
        'one': r'T=\tfrac12 I\dot q^2,\;\;V=m\,g\,c\,\sin q\quad\Rightarrow\quad \ct{I\,\ddot q}+\ck{m\,g\,c\,\cos q}=\ca{\tau}-\cg{b\,\dot q}',
        'full': r'\ct{M(q)\,\ddot q}+\cs{C(q,\dot q)\,\dot q}+\ck{g(q)}+\cp{J(q)^{\mathsf T}F}=\ca{\tau}-\cg{\tau_{\text{friction}}}',
        'M2': r'\ct{M}=' + b(r'A+2h\cos q_2&D+h\cos q_2\\D+h\cos q_2&D') + r',\quad \cs{C}=' + b(r'-h\,\dot q_2\sin q_2&-h\,(\dot q_1+\dot q_2)\sin q_2\\h\,\dot q_1\sin q_2&0'),
        'g2': r'\ck{g}=' + b(r'g_1\cos q_1+g_2\cos(q_1+q_2)\\g_2\cos(q_1+q_2)'),
        'skew': r'\dot q^{\mathsf T}\bigl(\dot M-2C\bigr)\dot q=0,\qquad M=M^{\mathsf T}\succ 0,\qquad \tau-\tau_{\text{friction}}-J^{\mathsf T}F=Y\,\pi',
        # A2.G12
        'tensor': r'I_c=' + b(r'I_{xx}&I_{xy}&I_{xz}\\I_{xy}&I_{yy}&I_{yz}\\I_{xz}&I_{yz}&I_{zz}'),
        'steiner': r'I_{\text{joint}}=I_c+m\,d^2',
        'out': r'\omega_i=\omega_{i-1}+\dot q_i\,z_i,\qquad a_i^{c}=a_i+\dot\omega_i\times r_i+\omega_i\times(\omega_i\times r_i)',
        'in': r'f_i=f_{i+1}+m_i\,a_i^{c},\qquad n_i=n_{i+1}+I_i\,\dot\omega_i+\omega_i\times I_i\,\omega_i+\text{levers}\times\text{forces}',
        'rotor': r'I_{\text{felt}}=I_{\text{link}}+N^2\,I_{\text{rotor}}',
        # A2.G13
        'explicit': r'q_{k+1}=q_k+h\,\dot q_k,\quad \dot q_{k+1}=\dot q_k+h\,\ddot q(q_k)',
        'semi': r'\dot q_{k+1}=\dot q_k+h\,\ddot q(q_k),\quad q_{k+1}=q_k+h\,\ca{\dot q_{k+1}}',
        'stribeck': r'\tau_f=\Bigl[\tau_c+(\tau_s-\tau_c)\,e^{-(\dot q/v_s)^2}\Bigr]\operatorname{sign}(\dot q)+b\,\dot q\quad(\dot q\neq 0)',
        # A2.G14
        'cubic': r's_3=3\sigma^2-2\sigma^3',
        'quintic': r's_5=10\sigma^3-15\sigma^4+6\sigma^5',
        'trapall': r'T=\frac{D}{v}+\frac{v}{a}\;\;\Bigl(D\ge\tfrac{v^2}{a}\Bigr),\qquad T=2\sqrt{\frac{D}{a}}\;\;\Bigl(D<\tfrac{v^2}{a}\Bigr)',
        'scale': r'\tau(t)=\underbrace{M q^{\prime}\,\ddot s+\bigl(M q^{\prime\prime}+C(q,q^{\prime})\,q^{\prime}\bigr)\dot s^2}_{\text{motion: }\times k^2}+\underbrace{g(q)}_{\text{weight: unchanged}}',
        # A2.G15
        'second': r'I\,\ddot e+(K_d+b)\,\dot e+K_p\,e=0,\qquad \omega_n=\sqrt{\frac{K_p}{I}},\qquad \zeta=\frac{K_d+b}{2\sqrt{I\,K_p}}',
        'routh': r'K_i<\frac{(K_d+b)\,K_p}{I}=\frac{3.1\cdot 20}{0.128}=484',
        # A2.G16
        'back': r'\dot S=e+k_b\,(\ca{\tau_{\text{sent}}}-\tau_{\text{wished}})',
        # A2.G17
        'ct': r'\ca{\tau}=\ct{M(q)}\bigl(\ddot q_d+K_d\,\dot e+K_p\,e\bigr)+\cs{C(q,\dot q)\,\dot q}+\ck{g(q)}\quad\Rightarrow\quad \ddot e+K_d\,\dot e+K_p\,e=0',
        # A2.G18
        'casc': r'\ddot x+\omega_i\,\dot x+\omega_i\,\omega_o\,x=\omega_i\,\omega_o\,x_d,\qquad \zeta=\tfrac12\sqrt{r},\qquad r=\frac{\omega_i}{\omega_o}',
    },
    'A2_part2_eq_',
)
