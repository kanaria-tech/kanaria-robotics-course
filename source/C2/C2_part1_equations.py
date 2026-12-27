import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

# colours: \ct speed (violet), \ca what the slide is about (orange), \cs force or measured (teal)
render(
    {
        # ── main part
        'words': r'\begin{aligned}\ct{\text{new speed}}&=\ct{\text{speed}}+\text{acceleration}\cdot\Delta t\\ \ca{\text{new height}}&=\ca{\text{height}}+\ct{\text{new speed}}\cdot\Delta t\end{aligned}',
        'spring': r'\cs{F}=\ca{K}\cdot\text{depth}',
        'stab': r'\Delta t\;<\;\frac{2}{\sqrt{\ca{K}/m}}',
        'pairs': r'\frac{n\,(n-1)}{2}',
        'mu': r'\tan\alpha=\ca{\mu}',
        'brake': r'\text{braking distance}=\frac{v^2}{2\,\ca{\mu}\,g}',
        'tun': r'\text{way per step}=\text{speed}\cdot\Delta t',
        'inertia': r'I=\ca{k}\,m\,r^2',
        # ── G1 integration
        'G1_exp': r'\begin{aligned}x_{k+1}&=x_k+h\,v_k\\ v_{k+1}&=v_k+h\,a(x_k)\end{aligned}',
        'G1_semi': r'\begin{aligned}v_{k+1}&=v_k+h\,a(x_k)\\ x_{k+1}&=x_k+h\,\ca{v_{k+1}}\end{aligned}',
        'G1_growth': r'E_{k+1}=\left(1+\ca{h^2\omega^2}\right)E_k',
        'G1_kept': r'\tfrac12 v^2+\tfrac12\omega^2x^2-\ca{\tfrac{h}{2}\,\omega^2\,x\,v}=\text{constant}',
        'G1_matrix': r'\begin{pmatrix}x\\ v\end{pmatrix}_{\!k+1}=\begin{pmatrix}1-h^2\omega^2 & h\,(1-2\zeta\omega h)\\ -h\,\omega^2 & 1-2\zeta\omega h\end{pmatrix}\begin{pmatrix}x\\ v\end{pmatrix}_{\!k}',
        'G1_limit': r'h<\frac{2}{\omega}\left(\sqrt{1+\ca{\zeta}^2}-\ca{\zeta}\right)',
        'G1_impl': r'\left(M+\ca{h D+h^2K}\right)\Delta v=h\,\left(f-h K v\right)',
        # ── G2 contact models
        'G2_zeta': r'\zeta=\frac{D}{2\sqrt{K m}}\qquad e\approx\exp\!\left(\frac{-\pi\,\zeta}{\sqrt{1-\zeta^2}}\right)',
        'G2_hc': r'F=K\,x\left(1+\tfrac32\,\ca{\alpha}\,\dot x\right)',
        'G2_comp': r'0\le \cs{\varphi}\;\;\perp\;\;\ca{\lambda}\ge 0',
        # min(Jv, 0): only the speed of approach counts. Without it an object that already leaves would be pulled back
        'G2_step': r'\begin{aligned}M\,(v^+-v)&=h\,f+J^{T}\ca{\lambda}\\ 0\le J v^++e\,\min(J v,0)\;&\perp\;\ca{\lambda}\ge 0\end{aligned}',
        'G2_mj': r'\dot v=\arg\min_{x}\;\tfrac12\left\|x-a_0\right\|_M^2+s\!\left(Jx-\ca{a^{*}}\right),\qquad \ca{a^{*}}=-b\,(Jv)-k\,\cs{\varphi}',
        # ── G3 cones and solvers
        'G3_cone': r'\sqrt{f_x^2+f_y^2}\;\le\;\ca{\mu}\,f_n',
        'G3_pgs': r'\ca{\lambda_i}\leftarrow\max\!\left(0,\;\lambda_i-\frac{(A\lambda+b)_i}{A_{ii}}\right)',
        # ── G5 coordinates
        'G5_red': r'M(q)\,\dot v+c(q,v)=\tau+J^{T}\lambda',
        'G5_max': r'\begin{pmatrix}M & -G^{T}\\ G & 0\end{pmatrix}\begin{pmatrix}\dot v\\ \lambda\end{pmatrix}=\begin{pmatrix}f\\ -\dot G v\,\ca{-\,2\alpha\,\dot g-\beta^2 g}\end{pmatrix}',
        # ── G6 inertia
        'G6_tri': r'I_x+I_y\ge I_z',
        'G6_size': r'a=\sqrt{\tfrac{6}{m}\,(I_y+I_z-I_x)}',
        'G6_steiner': r'I=I_c+m\,d^2',
        # ── G7 sensors
        'G7_depth': r'\sigma_z=\frac{z^2}{f\,b}\,\sigma_d',
        'G7_gyro': r'N=\frac{\ca{n}}{\sqrt2}\qquad \sigma=\frac{N}{\sqrt{\Delta t}}\qquad \sigma_{\text{angle}}=N\sqrt{t}',
        # ── G8 motors
        'G8_limit': r'\tau_{\max}(\omega)=\tau_0\left(1-\frac{\omega}{\omega_0}\right)',
        'G8_refl': r'J=J_{\text{link}}+\ca{N^2}J_{\text{rotor}}',
        # ── G9 gap
        'G9_rmse': r'e=\sqrt{\frac1n\sum_{k=1}^{n}\left\|x_k^{\text{real}}-x_k^{\text{sim}}\right\|^2}',
        'G9_mmrv': r'\text{MMRV}=\frac1N\sum_i\max_j\,\left|R_i-R_j\right|\cdot\left[\,\text{order of }i,j\text{ wrong in simulation}\,\right]',
    },
    'C2_part1_eq_',
)
