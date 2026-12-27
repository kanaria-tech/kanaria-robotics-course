import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # A5_part1_eq_def: A5, part 1, topic A5.1
        'def': r'\ca{\delta}=\frac{F\,\cs{L}^{3}}{3\,E\,\ct{I}}',
        # A5_part1_eq_defn: A5, part 1, topic A5.1
        'defn': r'\frac{20\,\text{N}\cdot(500\,\text{mm})^3}{3\cdot 69{,}000\,\tfrac{\text{N}}{\text{mm}^2}\cdot 29{,}419\,\text{mm}^4}=\ca{0.41\,\text{mm}}',
        # A5_part1_eq_com: A5, part 1, topic A5.1
        'com': r'\ca{z}=\frac{m_1 z_1+m_2 z_2+\dots}{m_1+m_2+\dots}',
        # A5_part1_eq_tip: A5, part 1, topic A5.1
        'tip': r'a_{\max}=g\,\frac{\cs{b}}{\ca{h}}',
        # A5_part1_eq_tipn: A5, part 1, topic A5.1
        'tipn': r'9.81\cdot\frac{\cs{0.15}}{\ca{0.30}}=\ck{4.9\,\tfrac{\text{m}}{\text{s}^2}}',
        # A5_part1_eq_tan: A5, part 1, topic A5.1
        'tan': r'\tan\alpha_{\max}=\frac{\cs{b}}{\ca{h}}',
        # A5_part1_eq_pay: A5, part 1, topic A5.1
        'pay': r'\ca{m}=\frac{\ct{\tau}-m_{\text{arm}}\,g\,\tfrac{r}{2}}{g\,\cs{r}}',
        # A5_part1_eq_fr: A5, part 1, topic A5.5
        'fr': r'F\le \ca{\mu}\,N',
        # A5_part1_eq_frs: A5, part 1, topic A5.5
        'frs': r'\tan\alpha_{\max}=\ca{\mu}',
        # A5_part1_eq_step: not on a slide
        'step': r'\frac{F}{W}=\frac{\sqrt{r^2-(r-\ca{h})^2}}{r-\ca{h}}',
        # A5_part1_eq_freq: A5, part 1, topic A5.7
        'freq': r'\ca{f}=\frac{1}{2\pi}\sqrt{\frac{\cs{k}}{m}}\approx\frac{15.8}{\sqrt{\delta\ \text{in mm}}}\,\text{Hz}',
        # A5_part1_eq_freqn: A5, part 1, topic A5.7
        'freqn': r'\frac{15.8}{\sqrt{0.41}}=\ca{25\,\text{Hz}}',
        # A5_part1_eq_cyc: A5, part 1, topic A5.7
        'cyc': r'3{,}600\cdot 16\cdot 365=\ca{21\ \text{million steps per year}}',
        # A5_part1_eq_curve: A5, part 1, topic A5.1
        'curve': r'v_{\max}=\sqrt{a_{\max}\,\cs{r}}',
        # A5_part1_eq_press: A5, part 1, topic A5.5
        'press': r'p=\frac{\cs{W}}{\ca{A}}',
        # ---- main slides
        'w': r'\ca{W}=\cs{m}\,g=5\,\text{kg}\cdot 9.81\,\tfrac{\text{N}}{\text{kg}}=\ca{49\,\text{N}}',
        'lever': r'\ct{\tau}=\ca{F}\cdot\cs{d}=49\,\text{N}\cdot 0.50\,\text{m}=\ct{24.5\,\text{Nm}}',
        'comn': r'\ca{h}=\frac{12\,\text{kg}\cdot 9.3\,\text{cm}+5\,\text{kg}\cdot 80\,\text{cm}}{17\,\text{kg}}=\ca{30\,\text{cm}}',
        'sig': r'\ca{\sigma}=\frac{\cs{F}}{\ct{A}}',
        'sf': r'\text{safety factor}=\frac{\ck{\text{stress it can carry}}}{\ca{\text{stress in use}}}',
        'slip': r'\text{slip}=\frac{\cs{v_{\text{wheel}}}-\ca{v_{\text{robot}}}}{\cs{v_{\text{wheel}}}}',
        'fsag': r'\ca{f}\approx\frac{15.8}{\sqrt{\cs{\delta}}}\ \text{Hz}',
        'stop': r's=\frac{v^2}{2\,a}=\frac{1.5^2}{2\cdot 3}=\ca{0.38\,\text{m}}',
        # ---- G1
        'g1back': r'\ck{N_{\text{back}}}\cdot 2b=m\,g\cos\theta\cdot \cs{b}-m\,g\sin\theta\cdot \ca{h}-m\,\ct{a}\cdot \ca{h}',
        'g1lim': r'\ct{a_{\max}}=g\left(\frac{\cs{b}}{\ca{h}}\cos\theta-\sin\theta\right)',
        'g1tr': r'\Delta N=\frac{m\,\ct{a}\,\ca{h}}{2b}',
        'g1edge': r'\ct{a_{\max}}(\mathbf{u})=\frac{g}{\ca{h}}\;\min_i\;\frac{\cs{d_i}}{\mathbf{n}_i\!\cdot\mathbf{u}}',
        'g1fall': r'I_{\text{o}}\,\ddot{\varphi}=m\,\ct{a}\,\ca{y}-m\,g\,\cs{x}',
        'g1v': r'v_{\text{fall}}=\sqrt{\frac{2\,g\,I_{\text{o}}\,\left(\sqrt{b^2+h^2}-h\right)}{m\,h^2}}',
        # ---- G2
        'g2stri': r'\mu(v)=\ck{\mu_k}+(\ca{\mu_s}-\ck{\mu_k})\,e^{-(v/v_s)^2}',
        'g2magic': r'\mu(s)=\ca{D}\,\sin\!\left(\ct{C}\arctan\!\big(\cs{B}s-E\,(\cs{B}s-\arctan \cs{B}s)\big)\right)',
        'g2ell': r'\left(\frac{\ca{F_x}}{\mu_x N}\right)^2+\left(\frac{\cs{F_y}}{\mu_y N}\right)^2\le 1',
        'g2cone': r'\sqrt{f_x^2+f_y^2}\le\mu f_z',
        'g2foot': r'|\tau_x|\le Y f_z,\quad |\tau_y|\le X f_z',
        # ---- G3
        'g3step': r'\frac{\ca{F}}{W}=\frac{\sqrt{r^2-(r-h)^2}}{r-h}',
        'g3mu': r'\frac{h}{r}\le 1-\frac{1}{\sqrt{1+\mu^2}}',
        'g3bek': r'p=\left(\frac{k_c}{\cs{w}}+k_\varphi\right)\ca{z}^{\,n}',
        # ---- G4
        'g4eps': r'\varepsilon=\frac{y}{R},\qquad \ca{\sigma}=E\,\frac{y}{R}',
        'g4m': r'M=\int \ca{\sigma}\,y\;dA=\frac{E}{R}\int y^2\,dA=\frac{E\,\ct{I}}{R}',
        'g4w': r"\ca{w''(x)}=\frac{M(x)}{E\,\ct{I}}=\frac{F\,(\cs{L}-x)}{E\,\ct{I}}",
        'g4d': r'\ca{w(\cs{L})}=\frac{F}{E\,\ct{I}}\left(\frac{\cs{L}^3}{2}-\frac{\cs{L}^3}{6}\right)=\frac{F\,\cs{L}^3}{3\,E\,\ct{I}}',
        'g4s': r'\ca{\sigma_{\max}}=\frac{M\,y_{\max}}{\ct{I}}',
        # ---- G5
        'g5m': r'm=\rho\,L\,A,\qquad k\propto\frac{E\,A^2}{L^3}\;\;\Rightarrow\;\; m\propto\frac{\rho}{\sqrt{E}}',
        'g5ply': r'\frac{1}{E(\theta)}=\frac{\cos^4\theta}{E_1}+\frac{\sin^4\theta}{E_2}+\left(\frac{1}{G_{12}}-\frac{2\nu_{12}}{E_1}\right)\sin^2\theta\cos^2\theta',
        # ---- G6
        'g6vm': r'\ca{\sigma_v}=\sqrt{\sigma^2+3\,\tau^2}=\sqrt{300^2+3\cdot 61^2}=\ca{318\,\text{MPa}}',
        'g6bt': r'\sigma=\frac{32\,M}{\pi d^3},\qquad \tau=\frac{16\,T}{\pi d^3}',
        'g6not': r'\ca{\sigma_{\max}}=\sigma\left(1+2\sqrt{\frac{\cs{a}}{\ct{\rho}}}\right)',
        # ---- G7
        'g7': r'\min_{\cs{x}}\; c=\mathbf{F}^{T}\mathbf{U}=\sum_e \cs{x_e}^{p}\,\mathbf{u}_e^{T}\mathbf{k}_0\mathbf{u}_e,\qquad \mathbf{K}(\cs{x})\,\mathbf{U}=\mathbf{F},\quad \overline{\cs{x}}=0.4',
        'g7d': r'\frac{\partial c}{\partial x_e}=-p\,x_e^{\,p-1}\,\mathbf{u}_e^{T}\mathbf{k}_0\mathbf{u}_e',
        # ---- G8
        'g8t': r'\ca{T}=\sqrt{\frac{1+(2\zeta q)^2}{(1-q^2)^2+(2\zeta q)^2}},\qquad q=\frac{f}{f_0}',
        'g8k': r'\ca{f_0}=\frac{1}{2\pi}\sqrt{\frac{k}{m}}=\frac{1}{2\pi}\sqrt{\frac{g}{\cs{\delta}}}',
        # ---- G9
        'g9b': r'N=N_0\left(\frac{\sigma_0}{\ca{\sigma_a}}\right)^{12.36}',
        'g9g': r'\frac{\ca{\sigma_a}}{S_e}+\frac{\cs{\sigma_m}}{S_u}=\frac{1}{n}',
        'g9m': r'D=\sum_i\frac{n_i}{N_i},\qquad D\approx 1:\ \text{end of life}',
        'g9p': r'\frac{da}{dN}=C\,(\Delta K)^{4},\quad \Delta K\propto\sqrt{a}\;\;\Rightarrow\;\;\frac{1}{a}=\frac{1}{a_0}-c\,N',
        # ---- G10
        'g10t': r'\ct{T}=K\,d\,\ca{F}=0.2\cdot 0.004\,\text{m}\cdot 3{,}370\,\text{N}=\ct{2.7\,\text{Nm}}',
        'g10p': r'\Phi=\frac{k_{\text{screw}}}{k_{\text{screw}}+k_{\text{plates}}}=\frac{92}{92+216}=0.30',
        'g10l': r'L_{10}=\left(\frac{C}{P}\right)^{3}\cdot 10^6\ \text{turns}',
        'g10f': r'f_{\text{outer}}=\frac{n}{2}\,f_s\left(1-\frac{d}{D}\right)=\frac{7}{2}\cdot 25\cdot\left(1-\frac{4}{15}\right)=\ca{64\,\text{Hz}}',
    },
    'A5_part1_eq_',
)
