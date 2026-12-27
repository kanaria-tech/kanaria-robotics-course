import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

# Colours: \cs teal (measured), \ct violet, \ca orange (the result or the error), \ck green, \cg grey, \cp amber
E = {
    # ---- main part
    'enc': r'\text{angle}=\frac{\cs{\text{count}}}{\text{counts per turn}}\cdot 360^\circ',
    'res': r'\frac{360^\circ}{4{,}096}=\ca{0.088^\circ}',
    'dblnum': r'\tfrac12\cdot 0.2\,\tfrac{\text{m}}{\text{s}^2}\cdot(10\,\text{s})^2\approx\ca{10\,\text{m}}',
    'fuse': r'\ck{\text{new tilt}}=0.99\,\bigl(\ck{\text{old tilt}}+\ca{\text{gyro}}\cdot\Delta t\bigr)+0.01\cdot\cs{\text{tilt from accelerometer}}',
    'fusenum': r'\ck{10.08^\circ}=0.99\,\bigl(\ck{10^\circ}+\ca{5\,\tfrac{^\circ}{\text{s}}}\cdot 0.01\,\text{s}\bigr)+0.01\cdot\cs{13^\circ}',
    'z': r'z=\frac{f\,b}{\ca{d}}',
    'znum': r'\frac{700\cdot 0.12\,\text{m}}{\ca{84}}=1.00\,\text{m}',
    'tof': r'\text{distance}=\frac{c\cdot\ca{t}}{2}',
    'son': r'\frac{343\,\frac{\text{m}}{\text{s}}\cdot \ca{5.83\,\text{ms}}}{2}=1.00\,\text{m}',
    'mass': r'\text{mass}=\frac{\cs{F}}{g}=\frac{4.9\,\text{N}}{9.81\,\text{m/s}^2}=0.50\,\text{kg}',
    'lev': r'\text{lever}=\frac{\ct{\tau}}{\cs{F}}=\frac{0.59\,\text{Nm}}{4.9\,\text{N}}=0.12\,\text{m}',
    'touch': r'\frac{\ct{0.59\,\text{Nm}}}{\cs{3.1\,\text{N}}}=0.19\,\text{m}',
    'twr': r'\text{flight time}=\frac{\cs{t_{\text{round}}}-\ct{t_{\text{reply}}}}{2}',
    # ---- G1
    'gray': r'\text{gray}=b\oplus\lfloor b/2\rfloor',
    'wcount': r'\omega\approx\frac{2\pi}{N}\cdot\frac{\ca{\Delta n}}{T}',
    'wtime': r'\omega\approx\frac{2\pi}{N}\cdot\frac{1}{\cs{\Delta t}}',
    # ---- G2
    'imu': r'\cs{\omega_m}=\omega+\ca{b(t)}+\cg{n(t)},\qquad \cs{a_m}=R^{\top}(a-g)+\ca{b_a(t)}+\cg{n_a(t)}',
    'arw': r'\sigma_\theta=\cg{N}\sqrt{t}',
    'allan': r'\sigma^2(\tau)=\tfrac12\Bigl\langle\bigl(\bar\omega_{k+1}-\bar\omega_k\bigr)^2\Bigr\rangle',
    # ---- G3
    'cf': r'\ck{\hat\theta}=\cs{\frac{1}{1+\tau s}}\,\theta_{\text{acc}}+\ca{\frac{\tau s}{1+\tau s}}\cdot\frac{\omega_{\text{gyro}}}{s}',
    'tau': r'\tau=\frac{\alpha}{1-\alpha}\,\Delta t=\frac{0.99}{0.01}\cdot 0.01\,\text{s}\approx 1\,\text{s}',
    'mahony1': r'\dot{\ck{\hat\theta}}=\omega_m-\ca{\hat b}+k_P\,(\theta_{\text{acc}}-\ck{\hat\theta})',
    'mahony2': r'\dot{\ca{\hat b}}=-k_I\,(\theta_{\text{acc}}-\ck{\hat\theta})',
    # ---- G4
    'mom': r'p=M(q)\,\dot q,\qquad \dot p=\tau+C^{\top}\!(q,\dot q)\,\dot q-g(q)-\tau_f+\ca{\tau_{\text{ext}}}',
    'obs': r'\cs{r}=K\Bigl(p(t)-p(0)-\int_0^t\bigl(\tau+C^{\top}\dot q-g-\tau_f+\cs{r}\bigr)\,dt\Bigr)',
    'obs2': r'\dot{\cs{r}}=K\,(\ca{\tau_{\text{ext}}}-\cs{r})',
    # ---- G5
    'dz': r'z=\frac{f b}{d}\;\Rightarrow\;\frac{dz}{dd}=-\frac{f b}{d^2}=-\frac{z^2}{f b}\;\Rightarrow\;\ca{\sigma_z}=\frac{z^2}{f b}\,\sigma_d',
    'phase': r'z=\frac{c}{4\pi f_m}\,\cs{\varphi},\qquad z_{\max}=\frac{c}{2f_m}',
    # ---- G6
    'lidar': r'P_{\text{received}}\;\propto\;P_{\text{sent}}\cdot\frac{\ca{\rho}\,\cos\alpha}{z^2}',
    'beam': r'p(z)=w_1\,p_{\text{hit}}+w_2\,p_{\text{short}}+w_3\,p_{\text{max}}+w_4\,p_{\text{random}}',
    # ---- G7
    'fb': r'\cs{f_b}=\frac{2z}{c}\cdot\frac{B}{T}\;\Rightarrow\; z=\frac{c\,T}{2B}\,\cs{f_b}',
    'dphi': r'\ca{\Delta\varphi}=\frac{4\pi\,v\,T_c}{\lambda}\;\Rightarrow\; v=\frac{\lambda}{4\pi T_c}\,\ca{\Delta\varphi}',
    'resz': r'\Delta z=\frac{c}{2B}',
    'resv': r'\Delta v=\frac{\lambda}{2\,N\,T_c}',
    'resa': r'\Delta\theta\approx\frac{2}{n\,\cos\theta}\,\text{rad}',
    # ---- G8
    'bayes': r'\underbrace{\frac{P(\text{object}\mid z_1,z_2)}{P(\text{free}\mid z_1,z_2)}}_{\text{odds after}}=\underbrace{\frac{P(\text{object})}{P(\text{free})}}_{\text{odds before}}\cdot\cs{\frac{P(z_1\mid\text{object})}{P(z_1\mid\text{free})}}\cdot\ct{\frac{P(z_2\mid\text{object})}{P(z_2\mid\text{free})}}',
    # ---- G9
    'grav': r'\cs{F}=R^{\top}m\,g+\ca{F_0},\qquad \ct{M}=c\times\bigl(R^{\top}m\,g\bigr)+\ca{M_0}',
    'photo': r'\begin{bmatrix}I_1\\I_2\\I_3\end{bmatrix}=\rho\begin{bmatrix}l_1^{\top}\\l_2^{\top}\\l_3^{\top}\end{bmatrix}n\;\Rightarrow\; n\propto L^{-1}I',
    'slope': r'\frac{\partial h}{\partial x}=-\frac{n_x}{n_z},\quad \frac{\partial h}{\partial y}=-\frac{n_y}{n_z}',
    # ---- G10
    'rho': r'\cs{\rho_i}=\sqrt{(\ca{x}-x_i)^2+(\ca{y}-y_i)^2+(\ca{z}-z_i)^2}\;+\;c\,\ca{\delta t}',
    'lsq': r'\Delta x=(H^{\top}H)^{-1}H^{\top}\Delta\rho',
    'hrow': r'H_i=\bigl(-e_i^{\top}\;\;1\bigr)',
    'dopeq': r'\sigma_{\text{east}}=\sigma_\rho\sqrt{Q_{11}},\qquad Q=(H^{\top}H)^{-1}',
    'phasegnss': r'\lambda\,\cs{\varphi_i}=\text{distance}_i+c\,\delta t+\text{errors}_i+\lambda\,\ca{N_i}',
    'sstwr': r'\text{error}\approx\tfrac12\,\ca{e}\,t_{\text{reply}}',
    'dstwr': r'\text{flight time}=\frac{R_1R_2-D_1D_2}{R_1+R_2+D_1+D_2}',
}
only = sys.argv[1:]
render({k: v for k, v in E.items() if not only or k in only}, 'A3_part1_eq_')
