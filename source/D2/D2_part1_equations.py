"""All equations of D2, part 1 (deck and Go deeper). Pictures: equations/D2_part1_eq_<name>.png

    python3 D2/D2_part1_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- main slides
        'weak': r'1.2\,\text{kg}\cdot 9.81\,\tfrac{\text{m}}{\text{s}^2}\cdot 0.30\,\text{m}=\ca{3.53\,\text{Nm}}\;>\;\cs{2\,\text{Nm}}',
        'gam': r'\text{sum}=\cp{r_1}+\ct{\gamma}\,\cp{r_2}+\ct{\gamma^2}\,\cp{r_3}+\ct{\gamma^3}\,\cp{r_4}+\dots',
        'q': r'\ck{Q(s,a)}\;\leftarrow\;\ck{Q(s,a)}+\ca{\alpha}\,\Bigl(\underbrace{\cp{r}+\ct{\gamma}\,\max_{a^\prime}\ck{Q(s^\prime,a^\prime)}}_{\text{what happened}}-\underbrace{\ck{Q(s,a)}}_{\text{what the table said}}\Bigr)',
        'qn': r'\ck{-7.88}+\ca{0.20}\,\bigl(\cp{-1.00}+\ct{0.95}\cdot(\ck{-6.95})-(\ck{-7.88})\bigr)=\ck{-7.82}',
        'days': r'4{,}096\cdot 1{,}500\cdot 24\cdot 0.02\,\text{s}\approx 2.95\ \text{million s}\approx\ct{34\,\text{days}}',
        'pg': r'\ct{\text{middle}}\;\leftarrow\;\ct{\text{middle}}+\ca{\alpha}\cdot\text{average of }\bigl(\ck{\text{result}}-\cg{\text{usual result}}\bigr)\bigl(\text{throw}-\ct{\text{middle}}\bigr)',
        'adv': r'\ck{\text{advantage}}\approx \cp{r}+\ct{\gamma}\,V(s^\prime)-V(s)',
        'advn': r'-0.40+0.95\cdot(-5.0)-(-6.0)=\ck{+0.85}',
        'pref': r'P(\ca{A}\text{ is better})=\frac{1}{1+e^{-(\ca{R_A}-\cs{R_B})}}',
        'model': r'\ck{\text{next state}}=\ct{f}\,(\cs{\text{state}},\;\ca{\text{action}})',
        # ---- D2.G1
        'G1_v': r'\ck{Q^*(s,a)}=\sum_{s^\prime}P(s^\prime\,|\,s,a)\Bigl[\cp{r(s,a,s^\prime)}+\ct{\gamma}\,\max_{a^\prime}\ck{Q^*(s^\prime,a^\prime)}\Bigr]',
        'G1_contr': r'\max_s\bigl|V_{k+1}(s)-V^*(s)\bigr|\;\le\;\ct{\gamma}\,\max_s\bigl|V_k(s)-V^*(s)\bigr|',
        'G1_rate': r'\sum_n\ca{\alpha_n}=\infty,\qquad\sum_n\ca{\alpha_n}^2<\infty',
        # ---- D2.G2
        'G2_n': r'G^{(n)}_t=\cp{r_{t+1}}+\ct{\gamma}\cp{r_{t+2}}+\dots+\ct{\gamma^{n-1}}\cp{r_{t+n}}+\ct{\gamma^n}\,\ck{V(s_{t+n})}',
        'G2_sarsa': r'\text{SARSA:}\quad\ck{Q(s,a)}\leftarrow\ck{Q(s,a)}+\ca{\alpha}\bigl(\cp{r}+\ct{\gamma}\,\ck{Q(s^\prime,a^\prime)}-\ck{Q(s,a)}\bigr)',
        'G2_double': r'\ck{Q_A(s,a)}\leftarrow\ck{Q_A(s,a)}+\ca{\alpha}\Bigl(\cp{r}+\ct{\gamma}\,\cs{Q_B}\bigl(s^\prime,\arg\max_{a^\prime}\ck{Q_A(s^\prime,a^\prime)}\bigr)-\ck{Q_A(s,a)}\Bigr)',
        # ---- D2.G3
        'G3_shift': r'\cp{r}+c\;\;\Rightarrow\;\;\ck{Q^*}+\frac{c}{1-\ct{\gamma}},\qquad\frac{1}{1-0.95}=20',
        'G3_shape': r'\cp{r^\prime}=\cp{r}+\ct{\gamma}\,\Phi(s^\prime)-\Phi(s)\;\;\Rightarrow\;\;\ck{Q^{\prime *}(s,a)}=\ck{Q^*(s,a)}-\Phi(s)',
        # ---- D2.G4
        'G4_loss': r'L(w)=\text{average of }\Bigl(\cp{r}+\ct{\gamma}\,\max_{a^\prime}\cs{Q_{\bar w}(s^\prime,a^\prime)}-\ck{Q_w(s,a)}\Bigr)^2,\qquad\cs{\bar w}\leftarrow 0.99\,\cs{\bar w}+0.01\,\ck{w}',
        # ---- D2.G5
        'G5_a': r'\nabla_\theta J=\nabla_\theta\sum_\tau p_\theta(\tau)\,\cp{R(\tau)}=\sum_\tau p_\theta(\tau)\,\nabla_\theta\ln p_\theta(\tau)\,\cp{R(\tau)}',
        'G5_b': r'\nabla_\theta J=\mathbb{E}\Bigl[\sum_t\ct{\gamma^t}\,\nabla_\theta\ln\ct{\pi_\theta(a_t|s_t)}\,\bigl(\cp{G_t}-\cg{b(s_t)}\bigr)\Bigr]',
        'G5_c': r'\sum_a\nabla_\theta\ct{\pi_\theta(a|s)}\,\cg{b(s)}=\cg{b(s)}\,\nabla_\theta\sum_a\ct{\pi_\theta(a|s)}=\cg{b(s)}\,\nabla_\theta 1=0',
        'G5_d': r'\nabla_\mu\ln\ct{\pi(a)}=\frac{a-\ct{\mu}}{\sigma^2}',
        # ---- D2.G6
        'G6_delta': r'\delta_t=\cp{r_{t+1}}+\ct{\gamma}\,V(s_{t+1})-V(s_t)',
        'G6_gae': r'\ck{A_t}=\delta_t+(\ct{\gamma}\ca{\lambda})\,\delta_{t+1}+(\ct{\gamma}\ca{\lambda})^2\,\delta_{t+2}+\dots',
        # ---- D2.G7
        'G7_clip': r'L=\text{average of }\min\bigl(\ct{\rho}\,\ck{A},\;\operatorname{clip}(\ct{\rho},\,1-\ca{\varepsilon},\,1+\ca{\varepsilon})\,\ck{A}\bigr),\qquad\ct{\rho}=\frac{\ct{\pi_{\text{new}}(a|s)}}{\cg{\pi_{\text{old}}(a|s)}}',
        # ---- D2.G8
        'G8_obj': r'J=\mathbb{E}\Bigl[\sum_t\ct{\gamma^t}\bigl(\cp{r_{t+1}}+\ca{\alpha}\,H(\pi(\cdot|s_t))\bigr)\Bigr],\qquad H=-\mathbb{E}\,[\ln\pi(a|s)]',
        'G8_target': r'y=\cp{r}+\ct{\gamma}\Bigl(\min_{i=1,2}\cs{Q_{\bar w_i}(s^\prime,a^\prime)}-\ca{\alpha}\ln\pi(a^\prime|s^\prime)\Bigr),\qquad a^\prime\sim\pi(\cdot|s^\prime)',
        'G8_tanh': r'a=\tanh u,\qquad\ln\pi(a|s)=\ln\mathcal{N}(u;\mu,\sigma)-\ln\bigl(1-\tanh^2u\bigr)',
        'G8_temp': r'J(\ca{\alpha})=\mathbb{E}\,\bigl[-\ca{\alpha}\ln\pi(a|s)-\ca{\alpha}\,\bar H\bigr]',
        # ---- D2.G9
        'G9_cql': r'\min_Q\;\ca{\kappa}\,\Bigl(\mathbb{E}_{s}\bigl[\ln\sum_a e^{Q(s,a)}\bigr]-\mathbb{E}_{s,a}\bigl[Q(s,a)\bigr]\Bigr)+\tfrac12\,\mathbb{E}\bigl[(Q(s,a)-y)^2\bigr]',
        'G9_iql': r'\min_V\;\mathbb{E}_{s,a}\bigl[\,\bigl|\ca{\tau}-1_{u<0}\bigr|\,u^2\,\bigr],\qquad u=Q(s,a)-V(s)',
        # ---- D2.G10
        'G10_track': r'\varphi(x)=\exp\!\left(-\frac{\lVert x\rVert^2}{0.25}\right)',
        # ---- D2.G12
        'G12_ars': r'\ct{W}\leftarrow\ct{W}+\frac{\ca{\alpha}}{b\,\sigma_R}\sum_{k\in\text{best }b}\bigl(\cp{R_k^+}-\cp{R_k^-}\bigr)\,\Delta_k',
        # ---- D2.G13
        'G13_err': r'e_{n+1}\le \ca{L}\,e_n+\varepsilon\quad\Rightarrow\quad e_n\le\varepsilon\,\frac{\ca{L}^{\,n}-1}{\ca{L}-1}',
        # ---- D2.G14
        'G14_five': r'\left(\tfrac{23}{30}\right)^5\approx 0.26',
    },
    'D2_part1_eq_',
)
