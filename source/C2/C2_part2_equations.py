"""Equations of C2, part 2.   export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"; .venv/bin/python C2/C2_part2_equations.py"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

# colours: \cs measured or true (teal), \ca what the slide is about (orange), \ct from the program or the model (violet)
render(
    {
        # ── main part
        'drive': r'\text{force}=\ca{\text{pull}}\cdot\text{way to the goal}-\ct{\text{brake}}\cdot\text{speed}',
        'news': r'\text{distance}=\text{speed}\cdot\ca{\text{delay}}',
        'newsn': r'3\,\tfrac{\text{m}}{\text{s}}\cdot\ca{0.05\,\text{s}}=0.15\,\text{m}',
        'push1': r'\ca{\text{friction}}=2\,\text{kg}\cdot 1.0\,\tfrac{\text{m}}{\text{s}^2}=\ca{2.0\,\text{N}}',
        'push2': r'\cs{\text{real push}}=2\,\text{kg}\cdot 4.1\,\tfrac{\text{m}}{\text{s}^2}+2.0\,\text{N}=\cs{10.2\,\text{N}}',
        'mass': r'\cs{m}=\frac{\text{real push}-\text{friction}}{\ca{\text{acceleration}}}',
        'massn': r'\frac{10.2\,\text{N}-2.0\,\text{N}}{\ca{2.05\,\text{m/s}^2}}=\cs{4\,\text{kg}}',
        'cost': r'10{,}000\cdot 5\cdot 7\,\text{s}\approx\ca{97\,\text{h}}',
        'rend': r'10{,}000\cdot 0.03\,\text{s}=300\,\text{s}=\cs{5\,\text{min}}',
        'res': r'\ca{r}=\cs{\text{measured}}-\ct{\text{expected}}',
        'load': r'\text{average load}=\frac{\text{average computing time}}{\text{time step}}=\frac{\ca{0.005\,\text{ms}}}{2\,\text{ms}}=\cs{0.25\%}',
        # ── G11 identification
        'G11_model': r'm\,\dot v(t)=\ca{s}\,F(t-\ca{\tau})-\ca{F_f}\,\operatorname{sign}v(t)',
        'G11_ls': r'\hat p=\left(A^{T}A\right)^{-1}A^{T}b',
        'G11_oe': r'\hat p=\arg\min_{p}\sum_{k=1}^{n}\bigl(\cs{y_k}-\ct{\hat y_k(p)}\bigr)^2',
        'G11_gn': r'\Delta p=\left(J^{T}J+\lambda D\right)^{-1}J^{T}\ca{r}',
        'G11_cov': r'C=\hat\sigma^2\left(J^{T}J\right)^{-1},\qquad \hat\sigma^2=\frac{\ca{r}^{T}\ca{r}}{n-3},\qquad \hat p_i\pm 1.97\sqrt{C_{ii}}',
        # ── G12 movement
        'G12_info': r'\mathcal{I}(\ca{u})=\frac{1}{\sigma^2}\,J(\ca{u})^{T}J(\ca{u})\qquad \ca{u^{*}}=\arg\max_{\ca{u}}\,\det\,\mathcal{I}(\ca{u})',
        # ── G13 identifiability
        'G13_scale': r'\dot v(t)=\frac{\ca{s}}{\ca{m}}\,F(t-\tau)-\frac{\ca{F_f}}{\ca{m}}\,\operatorname{sign}v(t)',
        'G13_plate': r'\ca{m}=\Delta m\,\frac{a_2}{a_1-a_2}=2\,\text{kg}\cdot\frac{2.05}{4.10-2.05}=2\,\text{kg}',
        # ── G14 residuals
        'G14_rho': r'\rho_1=\frac{\sum_k (r_k-\bar r)(r_{k+1}-\bar r)}{\sum_k (r_k-\bar r)^2}\,,\qquad \left|\rho_1\right|<\frac{1.96}{\sqrt{n}}=0.13',
        # ── G15 sensitivity
        'G15_sobol': r'S_i=\frac{\operatorname{Var}\bigl(\mathbb{E}[y\mid \ca{p_i}]\bigr)}{\operatorname{Var}(y)}\qquad S_{Ti}=1-\frac{\operatorname{Var}\bigl(\mathbb{E}[y\mid \text{all but }\ca{p_i}]\bigr)}{\operatorname{Var}(y)}',
        'G15_phase': r'\varphi_{\text{lost}}=\omega_c\,\ca{\tau}\qquad \ca{\tau_{\max}}=\frac{\varphi_m}{\omega_c}',
        # ── G16 randomisation
        'G16_goal': r'\theta^{*}=\arg\min_{\theta}\;\mathbb{E}_{\ca{\xi}\sim p(\ca{\xi})}\bigl[J(\theta,\ca{\xi})\bigr]',
        'G16_bias': r'\mathbb{E}\Bigl[\min_{\theta}\tfrac1n\textstyle\sum_i J(\theta,\ca{\xi_i})\Bigr]\;\le\;\min_{\theta}\;\mathbb{E}_{\ca{\xi}}\bigl[J(\theta,\ca{\xi})\bigr]',
        'G16_cvar': r'\operatorname{CVaR}_{\alpha}(J)=\min_{c}\Bigl(c+\tfrac{1}{1-\alpha}\,\mathbb{E}\bigl[\max(0,\,J-c)\bigr]\Bigr)',
        # ── G17 ranges
        'G17_bayes': r'\underbrace{p(\ca{\xi}\mid \cs{y})}_{\text{range after}}\;\propto\;\underbrace{p(\cs{y}\mid\ca{\xi})}_{\text{fit to the data}}\;\underbrace{p(\ca{\xi})}_{\text{range before}}',
        # ── G18 adaptation
        'G18_rls': r'\begin{aligned}K&=\frac{P\varphi}{\sigma^2+\varphi P\varphi}\\ \ca{\hat a}&\leftarrow\ca{\hat a}+K\,(\cs{v}-\varphi\,\ca{\hat a})\\ P&\leftarrow(1-K\varphi)\,P\end{aligned}',
        'G18_wrong': r'\frac{\ca{\hat m}}{m}=\frac{\hat s\,F-\hat F_f}{s\,F-F_f}',
        # ── G19 trials
        'G19_three': r'(1-\ca{p})^{n}=0.05\quad\Rightarrow\quad \ca{p}\approx\frac{3}{n}',
        # ── G21 alarm
        'G21_cusum': r'\ca{g_k}=\max\left(0,\;\ca{g_{k-1}}+z_k-\kappa\right),\qquad \text{alarm if }\ca{g_k}>h',
    },
    'C2_part2_eq_',
)
