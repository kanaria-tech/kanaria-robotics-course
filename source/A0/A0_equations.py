"""Formulas of lecture A0 as pictures.   Set the TeX path first, see docs/HOWTO.md.   .venv/bin/python A0/A0_equations.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A0']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
Q1, Q2 = r'\ct{q_1}', r'\ca{q_2}'
render(
    {
        # ------------------------------------------------ main part
        'len': r'\ell=\sqrt{\cx{x}^2+\cy{y}^2}',
        'xy': r'\cx{x}=\ell\,\cos\ct{\theta}\qquad \cy{y}=\ell\,\sin\ct{\theta}',
        'fk': r'\begin{aligned}\cx{x}&=20\cos ' + Q1 + r'+15\cos(' + Q1 + '+' + Q2 + r')\\ \cy{y}&=20\sin ' + Q1 + r'+15\sin(' + Q1 + '+' + Q2 + r')\end{aligned}',
        'atan': r'\ct{\theta}=\operatorname{atan2}(\cy{y},\,\cx{x})',
        'rad': r'b=r\,\ct{\theta}',
        'mv': b(r'\cx{0.8}&\cy{-0.6}\\ \cx{0.6}&\cy{0.8}') + b(r'2\\1') + '=2' + b(r'\cx{0.8}\\\cx{0.6}') + '+1' + b(r'\cy{-0.6}\\\cy{0.8}') + '=' + b(r'1\\2'),
        'rot': r'R=' + b(r'\cx{\cos\ct{\theta}}&\cy{-\sin\ct{\theta}}\\ \cx{\sin\ct{\theta}}&\cy{\cos\ct{\theta}}'),
        'slope': r'\ca{v}=\frac{\Delta p}{\Delta t}',
        'mean': r'\bar x=\frac{1}{N}\sum_{i=1}^{N}x_i',
        'sigma': r'\ct{\sigma}=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\bar x)^2}',
        'sqrtn': r'\frac{\ct{\sigma}}{\sqrt N}',
        'improve': r'\text{new angle}=\text{angle}-\text{step}\times\text{gap}\times\text{slope}',
        # ------------------------------------------------ A0.G1
        'linear': r'A(a\,\mathbf u+b\,\mathbf v)=a\,A\mathbf u+b\,A\mathbf v',
        'basis': r'A_{\text{new}}=B^{-1}A\,B,\qquad B=\bigl[\,\cx{\mathbf b_1}\;\;\cy{\mathbf b_2}\,\bigr]',
        'det': r'\det' + b(r'a&b\\c&d') + r'=ad-bc,\qquad \det(AB)=\det A\,\det B',
        # ------------------------------------------------ A0.G2
        'solve': b(r'2&1\\1&3') + b(r'x_1\\x_2') + '=' + b(r'5\\10') + r'\;\Rightarrow\;' + b(r'x_1\\x_2') + r'=\frac15' + b(r'3&-1\\-1&2') + b(r'5\\10') + '=' + b(r'1\\3'),
        'pinvwide': r'A^{+}=A^{\mathsf T}\bigl(A A^{\mathsf T}\bigr)^{-1}',
        'pinvtall': r'A^{+}=\bigl(A^{\mathsf T}A\bigr)^{-1}A^{\mathsf T}',
        'pinvnum': r'A=' + b(r'1&2') + r',\quad A^{+}=' + b(r'1\\2') + r'\cdot\tfrac{1}{5}=' + b(r'0.2\\0.4') + r',\quad A^{+}\,10=' + b(r'2\\4'),
        # ------------------------------------------------ A0.G3
        'eig': r'A\,\ca{\mathbf v}=\ca{\lambda}\,\ca{\mathbf v},\qquad \det(A-\ca{\lambda} I)=0',
        'eignum': b(r'2&1\\1&2') + b(r'1\\1') + r'=\ca{3}' + b(r'1\\1') + r',\qquad' + b(r'2&1\\1&2') + b(r'1\\-1') + r'=\cs{1}' + b(r'1\\-1'),
        'power': r'A^n=V\Lambda^nV^{-1},\qquad A^n\mathbf x=c_1\ca{\lambda_1^n}\mathbf v_1+c_2\cs{\lambda_2^n}\mathbf v_2',
        'rooms': b(r'0.9&0.2\\0.1&0.8') + r',\quad \lambda_1=1,\;\;\lambda_2=0.7',
        # ------------------------------------------------ A0.G4
        'grad': r'\nabla g=' + b(r'\partial g/\partial ' + Q1 + r'\\ \partial g/\partial ' + Q2) + '=' + b(r'-0.390\\-0.234') + r'\,\tfrac{\text{cm}}{\text{degree}}',
        'chain': r'\frac{\partial g}{\partial ' + Q1 + r'}=\frac{\partial g}{\partial \cx{x}}\frac{\partial \cx{x}}{\partial ' + Q1 + r'}+\frac{\partial g}{\partial \cy{y}}\frac{\partial \cy{y}}{\partial ' + Q1 + '}',
        'jac': r'J=\frac{\partial(\cx{x},\cy{y})}{\partial(' + Q1 + ',' + Q2 + ')}=' + b(r'-y&-(y-y_e)\\ x&x-x_e'),
        'gradj': r'\nabla g=-J^{\mathsf T}\,\frac{\mathbf e}{\lVert \mathbf e\rVert},\qquad \mathbf e=\text{target}-\text{pencil}',
        # ------------------------------------------------ A0.G5
        'svd': r'A=U\,\Sigma\,V^{\mathsf T},\qquad \kappa(A)=\frac{\ca{\sigma_{\max}}}{\cs{\sigma_{\min}}}',
        'cond': r'\frac{\lVert\delta\mathbf x\rVert}{\lVert\mathbf x\rVert}\;\le\;\kappa(A)\,\frac{\lVert\delta\mathbf b\rVert}{\lVert\mathbf b\rVert}',
        # ------------------------------------------------ A0.G6
        'lsq': r'\min_{\mathbf x}\lVert \mathbf y-A\mathbf x\rVert^2\;\Longleftrightarrow\;A^{\mathsf T}(\mathbf y-A\mathbf x)=0\;\Longleftrightarrow\;A^{\mathsf T}\!A\,\mathbf x=A^{\mathsf T}\mathbf y',
        'lsqnum': b(r'5&3\\3&3') + b(r'\text{slope}\\ \text{height}') + '=' + b(r'11\\8') + r'\;\Rightarrow\;' + b(r'1.50\\1.17'),
        'weights': r'\hat x=\frac{x_1/\sigma_1^2+x_2/\sigma_2^2}{1/\sigma_1^2+1/\sigma_2^2},\qquad \frac{1}{\sigma^2}=\frac{1}{\sigma_1^2}+\frac{1}{\sigma_2^2}',
        # ------------------------------------------------ A0.G7
        'gauss': r'p(x)=\frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}}',
        'cov': r'C=\frac{1}{N}\sum_i(\mathbf p_i-\bar{\mathbf p})(\mathbf p_i-\bar{\mathbf p})^{\mathsf T}=' + b(r'\sigma_x^2&\rho\,\sigma_x\sigma_y\\ \rho\,\sigma_x\sigma_y&\sigma_y^2'),
        'prop': r'C_{\text{point}}\approx J\,C_{\text{angles}}\,J^{\mathsf T}=' + b(r'29.1&-13.2\\-13.2&7.8') + r'\,\text{mm}^2',
        # ------------------------------------------------ A0.G8
        'eps': r'\text{fl}(a\circ b)=(a\circ b)(1+\delta),\qquad |\delta|\le 2^{-53}\approx1.1\times10^{-16}',
        'hone': r'\frac{f(x+h)-f(x)}{h}',
        'htwo': r'\frac{f(x+h)-f(x-h)}{2h}',
        'herr': r'\text{error}\approx\underbrace{\frac{h}{2}\,|f^{\prime\prime}|}_{\ca{\text{step too large}}}+\underbrace{\frac{2\cdot10^{-16}|f|}{h}}_{\cx{\text{digits run out}}}',
        # ------------------------------------------------ A0.G9
        'half': r'\text{gap}\times\nabla\text{gap}=\nabla\bigl(\tfrac12\text{gap}^2\bigr)=-J^{\mathsf T}\mathbf e',
        'conv': r'\mathbf e_{\text{new}}\approx(I-\alpha JJ^{\mathsf T})\,\mathbf e\qquad\Rightarrow\qquad 0<\ct{\alpha}<\frac{2}{\sigma_{\max}^2}',
        'newton': r'\mathbf q_{\text{new}}=\mathbf q+J^{-1}\mathbf e',
        # ------------------------------------------------ A0.G10
        'rules': r'a^m a^n=a^{m+n},\quad a^{-n}=\frac{1}{a^n},\quad \log(ab)=\log a+\log b,\quad \log a^n=n\log a',
        'ode': r'\dot x=-\frac{x}{T}\qquad\Longrightarrow\qquad x(t)=x(0)\,e^{-t/T}',
        'logprob': r'\ln\prod_i p_i=\sum_i\ln p_i',
    },
    'A0_eq_',
)
