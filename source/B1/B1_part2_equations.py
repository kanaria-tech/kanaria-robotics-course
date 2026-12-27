"""Equations of B1, part 2, that were added for the main slides and for Go deeper.
The older ones (cost of transport, pendulum, capture point, leaning, hover power, ...) are in B1_shared_equations.py.

    .venv/bin/python B1/B1_part2_equations.py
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
        'run': r'\cs{v}=\sqrt{0.5\;g\;\ell}',
        'aim': r'\sin\ca{\alpha}=\frac{\ct{\text{current}}}{\cs{\text{speed of the boat}}}=\frac{0.6}{1.0}\;\Rightarrow\;\ca{\alpha}=37^\circ',
        # B1.G11 pendulum and capture point
        'sol': r'x(t)-p=(x_0-p)\,\cosh\omega t+\frac{v_0}{\omega}\,\sinh\omega t\qquad \omega=\sqrt{\frac{g}{h}}',
        'zmp': r'\ddot x=\frac{g}{h}\,(x-\ca{p})\quad\Rightarrow\quad |\ddot x|\le\frac{g}{h}\,d',
        'dcm': r'\ct{\xi}=x+\frac{\cs{v}}{\omega}\qquad \dot{\ct{\xi}}=\omega\,(\ct{\xi}-\ca{p})\qquad \dot x=-\omega\,(x-\ct{\xi})',
        'rule': r'\ca{p}=\ct{\xi}-b\qquad b=\frac{S}{e^{\omega T}-1}',
        # B1.G12 hybrid system
        'hyb': r'\begin{cases}\dot x=f(x)+g(x)\,\ca{u} & x\notin\mathcal S\\ x^+=\Delta(x^-) & x^-\in\mathcal S\end{cases}',
        'impact': r'\ca{\Omega^+}=\cos(2\alpha)\;\cs{\Omega^-}',
        'map': r'\ca{\Omega_{k+1}^2}=\cos^2(2\alpha)\left(\cs{\Omega_k^2}+\frac{4g}{\ell}\sin\alpha\,\sin\gamma\right)',
        'virt': r'y=h_0(q)-h_d\big(\theta(q)\big)\;\rightarrow\;0',
        # B1.G13 gaits
        'duty': r'\beta=\frac{T_{\text{ground}}}{T_{\text{cycle}}}',
        'froude': r'\frac{m\,\cs{v}^2/\ell}{m\,g}=\frac{\cs{v}^2}{g\,\ell}=\text{Fr}',
        # B1.G14 quadrotor
        'trans': r'm\,\ddot{\mathbf p}=\ca{F}\,R\,\mathbf e_z-m\,g\,\mathbf e_z-c\,(\dot{\mathbf p}-\mathbf w)',
        'rot': r'\dot R=R\,[\boldsymbol\omega]_\times\qquad J\,\dot{\boldsymbol\omega}=\ct{\boldsymbol\tau}-\boldsymbol\omega\times J\boldsymbol\omega',
        'alloc': b(r'\ca{F}\\ \ct{\tau_x}\\ \ct{\tau_y}\\ \ct{\tau_z}') + '=' + b(r'1&1&1&1\\ \ell&-\ell&\ell&-\ell\\ -\ell&-\ell&\ell&\ell\\ -c&c&c&-c') + b(r'f_1\\ f_2\\ f_3\\ f_4'),
        'inv': r'f_i=\frac14\left(\ca{F}\;\pm\;\frac{\ct{\tau_x}}{\ell}\;\pm\;\frac{\ct{\tau_y}}{\ell}\;\pm\;\frac{\ct{\tau_z}}{c}\right)',
        # B1.G15 attitude control
        'loop': r'\ddot\theta_{\text{order}}=K_R\big(\ca{K_A}(\theta^*-\theta)-\dot\theta\big)\qquad T\,\dddot\theta=\ddot\theta_{\text{order}}-\ddot\theta',
        'routh': r'T s^3+s^2+K_R\,s+K_R K_A=0\;\Rightarrow\;K_A\,T<1',
        'samp': r'\mathbf z_{k+1}=(A_h-B_h K)\,\mathbf z_k\qquad \ca{\max|\lambda|}<1',
        'eR': r'\ca{\mathbf e_R}=\tfrac12\left(R_d^{\!\top}R-R^{\!\top}R_d\right)^{\!\vee}\qquad \ct{\boldsymbol\tau}=-k_R\,\ca{\mathbf e_R}-k_\omega\,\mathbf e_\omega+\boldsymbol\omega\times J\boldsymbol\omega',
        # B1.G16 flat outputs
        'flat': r'\mathbf t=\ca{\ddot{\mathbf p}}+g\,\mathbf e_z\qquad F=m\,|\mathbf t|\qquad R\,\mathbf e_z=\frac{\mathbf t}{|\mathbf t|}',
        'jerk': r'\mathbf h=\frac{m}{F}\Big(\ca{\dddot{\mathbf p}}-(\mathbf z_B\!\cdot\ca{\dddot{\mathbf p}})\,\mathbf z_B\Big)\qquad \omega_x=-\mathbf h\cdot\mathbf y_B\qquad \omega_y=\mathbf h\cdot\mathbf x_B',
        'snap': r'\min_{\mathbf p(t)}\int_0^{T}\left|\frac{d^4\mathbf p}{dt^4}\right|^2dt',
        # B1.G17 power
        'mom': r'F=\underbrace{\rho A v}_{\text{air per second}}\cdot 2v\quad\Rightarrow\quad \cs{v}=\sqrt{\frac{F}{2\rho A}}\qquad P=F\,\cs{v}',
        'batt': r't\sim\frac{b}{(m+b)^{3/2}}\qquad \frac{dt}{db}=0\;\Rightarrow\;b=2m',
        'glau': r'\cs{v_i}=\frac{F}{2\rho A\,|\mathbf V+\mathbf v_i|}\qquad P=F\,(\cs{v_i}+V\sin\theta)+P_{\text{blades}}',
        # B1.G18 water
        'foss': r'(M_{\text{body}}+\ca{M_A})\,\dot{\boldsymbol\nu}+C(\boldsymbol\nu)\,\boldsymbol\nu+\ct{D(\boldsymbol\nu)\,\boldsymbol\nu}+\cs{\mathbf g(\boldsymbol\eta)}=\boldsymbol\tau',
        'drag': r'\ct{F}=\tfrac12\,\rho\,C\,A\,v^2\qquad \ca{m_A}=\tfrac12\,\rho\,V\;\text{(sphere)}',
        'meta': r'GM=\underbrace{KB}_{D/2}+\underbrace{BM}_{W^2/(12\,D)}-KG\qquad \tau=-m\,g\;GM\,\sin\varphi',
        'glide': r'\tan\ca{\gamma}=\frac{\text{drag}}{\text{lift}}\qquad v^2=\frac{2\,(m-\rho V)\,g\,\cos\gamma}{\rho\,S\,C_L}',
        # B1.G19 space
        'wheel': r'I_b\,\ct{\omega}+I_w(\ct{\omega}+\ca{\Omega})=0\quad\Rightarrow\quad\ct{\omega}=-\frac{I_w}{I_b+I_w}\,\ca{\Omega}',
        'gjac': r'H_b\,\ct{\boldsymbol\omega_b}+H_m\,\ca{\dot{\mathbf q}}=0\quad\Rightarrow\quad\mathbf v_{\text{hand}}=\big(J_m-J_b H_b^{-1}H_m\big)\,\ca{\dot{\mathbf q}}',
        # B1.G20 hand error
        'cov': r'P_{\text{hand}}=J\,P\,J^{\!\top}\qquad J=' + b(r'1&0&-\ell\sin\varphi\\ 0&1&\ell\cos\varphi'),
        'perf': r'\Pr(|e|<a)=\operatorname{erf}\!\left(\frac{a}{\sqrt2\,\ca{\sigma}}\right)',
        # B1.G21 soft arms and snakes
        'pcc': r'T(\ca{\kappa},\ell)=' + b(r'\cos\ca{\kappa}\ell&\sin\ca{\kappa}\ell&(1-\cos\ca{\kappa}\ell)/\ca{\kappa}\\ -\sin\ca{\kappa}\ell&\cos\ca{\kappa}\ell&\sin(\ca{\kappa}\ell)/\ca{\kappa}\\ 0&0&1'),
        'fric': r'\mathbf f=-c_t\,(\mathbf v\cdot\mathbf t)\,\mathbf t-\ca{c_n}\,(\mathbf v\cdot\mathbf n)\,\mathbf n\qquad \int\mathbf f\,ds=0\qquad \int\mathbf r\times\mathbf f\,ds=0',
        'iso': r'\ca{c_n}=c_t=c\;\Rightarrow\;\int\mathbf f\,ds=-c\int\mathbf v\,ds=-c\,L\,\mathbf v_{\text{centre}}=0',
        'reyn': r'\text{Re}=\frac{\cs{v}\,\ell}{\nu}',
    },
    'B1_part2_eq_',
)
