import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # A4_part1_eq_fbi: A4, part 1, topic A4.1
        'fbi': r'\ca{F}=B\,\cp{I}\,l',
        # A4_part1_eq_tk: A4, part 1, topic A4.1
        'tk': r'\ca{T}=K\cdot\cp{I}',
        # A4_part1_eq_back: A4, part 1, topic A4.1
        'back': r'\cs{U}=R\,\cp{I}+K\,\ct{\omega}',
        # A4_part1_eq_stall: not on a slide
        'stall': r'\ca{T_{\text{stall}}}=K\,\frac{\cs{U}}{R}=0.05\cdot\frac{24}{1.2}=\ca{1.0\,\text{Nm}}',
        # A4_part1_eq_noload: not on a slide
        'noload': r'\ct{\omega_0}=\frac{\cs{U}}{K}=\frac{24}{0.05}=\ct{480\,\tfrac{\text{rad}}{\text{s}}}\approx 4600\,\text{rpm}',
        # A4_part1_eq_pow: not on a slide
        'pow': r'\ck{P}=\ca{T}\cdot\ct{\omega}',
        # A4_part1_eq_heat: A4, part 1, topic A4.1
        'heat': r'\text{heat}=\cp{I}^2R',
        # A4_part1_eq_heat2: A4, part 1, topic A4.1
        'heat2': r'2\,T\;\Rightarrow\;2\,\cp{I}\;\Rightarrow\;\ca{4\times}\text{ heat}',
        # A4_part1_eq_pwm: A4, part 1, topic A4.2
        'pwm': r'\cs{U_{\text{motor}}}=\text{duty}\cdot U_{\text{battery}}',
        # A4_part1_eq_step: A4, part 1, topic A4.1
        'step': r'\frac{360^\circ}{200}=\ca{1.8^\circ}',
        # A4_part1_eq_park: A4, part 1, topic A4.2
        'park': r'\begin{bmatrix}i_d\\\cp{i_q}\end{bmatrix}=R(-\theta)\begin{bmatrix}i_\alpha\\i_\beta\end{bmatrix}',
        # A4_part1_eq_tq: A4, part 1, topic A4.2
        'tq': r'\ca{T}=K\cdot\cp{i_q}',
        # A4_part1_eq_gT: A4, part 1, topic A4.3
        'gT': r'\ca{T_{\text{out}}}=\eta\,G\,T_{\text{motor}}',
        # A4_part1_eq_gw: A4, part 1, topic A4.3
        'gw': r'\ct{\omega_{\text{out}}}=\frac{\omega_{\text{motor}}}{G}',
        # A4_part1_eq_ref: A4, part 1, topic A4.3
        'ref': r'J_{\text{felt}}=\ca{G^2}\,J_{\text{rotor}}',
        # A4_part1_eq_refn: not on a slide
        'refn': r'\frac{100^2\cdot 5\cdot10^{-5}}{0.1^2}=\ca{50\,\text{kg}}',
        # A4_part1_eq_plan: A4, part 1, topic A4.3
        'plan': r'G=1+\frac{Z_{\text{ring}}}{Z_{\text{sun}}}',
        # A4_part1_eq_harm: A4, part 1, topic A4.3
        'harm': r'G=\frac{Z_{\text{flex}}}{Z_{\text{ring}}-Z_{\text{flex}}}=\frac{200}{2}=\ca{100}',
        # A4_part1_eq_cyc: A4, part 1, topic A4.3
        'cyc': r'G=\frac{Z_{\text{disc}}}{Z_{\text{pins}}-Z_{\text{disc}}}',
        # A4_part1_eq_ramp: A4, part 1, topic A4.4
        'ramp': r'\ca{F}=m\,g\,\sin\alpha=40\cdot 9.81\cdot\sin 12^\circ=\ca{82\,\text{N}}',
        # A4_part1_eq_wt: A4, part 1, topic A4.4
        'wt': r'\ca{T_{\text{wheel}}}=\frac{F\,r}{2}=\frac{82\cdot0.1}{2}=\ca{4.1\,\text{Nm}}',
        # A4_part1_eq_ww: A4, part 1, topic A4.4
        'ww': r'\ct{\omega_{\text{wheel}}}=\frac{v}{r}=\frac{1}{0.1}=\ct{10\,\tfrac{\text{rad}}{\text{s}}}',
        # A4_part1_eq_gmin: A4, part 1, topic A4.4
        'gmin': r'\ca{G}\;\geq\;\frac{4.1\,\text{Nm}}{0.8\cdot 0.2\,\text{Nm}}\approx\ca{26}',
        # A4_part1_eq_gmax: A4, part 1, topic A4.4
        'gmax': r'\ct{G}\;\leq\;\frac{24\,\text{V}-2.9\,\text{V}}{0.05\cdot 10}\approx\ct{42}',
        # A4_part1_eq_rms: A4, part 1, topic A4.4
        'rms': r'\cp{I_{\text{rms}}}=\sqrt{\frac{8^2\cdot 5+3.4^2\cdot 10+0.6^2\cdot 45}{60}}=\cp{2.7\,\text{A}}',
        # A4_part1_eq_rip: A4, part 1, topic A4.2
        'rip': r'\text{ripple}\approx\frac{U}{4\,L\,\ca{f}}',
        # A4_part1_eq_end: not on a slide
        'end': r'25+\cp{I}^2R\cdot 5.2',
        # A4_part1_eq_door: A4, part 1, opening
        'door': r'\ca{T}=\ca{F}\cdot\cs{d}',
        # Go deeper, A4.G1
        'g1u': r'\cs{U}=R\,\cp{I}+L\,\frac{\mathrm{d}\cp{I}}{\mathrm{d}t}+K\,\ct{\omega}',
        'g1t': r'J\,\frac{\mathrm{d}\ct{\omega}}{\mathrm{d}t}=K\,\cp{I}-\ca{T_{\text{load}}}-T_{\text{friction}}',
        'g1line': r'\ca{T}=\frac{K}{R}\,(\cs{U}-K\,\ct{\omega})',
        'g1eff': r'\eta_{\max}=\Bigl(1-\sqrt{I_0/I_{\text{stall}}}\Bigr)^2',
        'g1tau': r'\tau_{\text{el}}=\frac{L}{R}\qquad\tau_{\text{mech}}=\frac{J\,R}{K^2}\qquad K_{\text{m}}=\frac{K}{\sqrt{R}}',
        # A4.G2
        'g2kv': r'K\,[\text{Nm/A}]=\frac{60}{2\pi\,K_V\,[\text{rpm/V}]}',
        # A4.G3
        'g3ode': r'C\,\frac{\mathrm{d}\vartheta}{\mathrm{d}t}=\cp{I}^2R(\vartheta)-\frac{\vartheta-\vartheta_{\text{air}}}{R_{\text{th}}}',
        'g3r': r'R(\vartheta)=R_{25}\,\bigl(1+0.0039\,(\vartheta-25)\bigr)',
        # A4.G4
        'g4rip': r'\Delta\cp{I}=\frac{D\,(1-D)\,U}{L\,\ca{f}}\;\leq\;\frac{U}{4\,L\,\ca{f}}',
        'g4cap': r'U(t)=\sqrt{U_0^2+\frac{2\,P\,t}{C}}',
        # A4.G5
        'g5clarke': r'i_\alpha=i_a\qquad i_\beta=\frac{i_a+2\,i_b}{\sqrt3}',
        'g5torque': r'\ca{T}=\tfrac32\,p\,\bigl(\lambda\,\cp{i_q}+(L_d-L_q)\,i_d\,\cp{i_q}\bigr)',
        'g5gain': r'K_P=L\,\omega_c\qquad K_I=R\,\omega_c',
        'g5weak': r'\sqrt{(R i_d-\omega_e L i_q)^2+(R i_q+\omega_e L i_d+\omega_e\lambda)^2}\leq\frac{U}{\sqrt3}',
        # A4.G6
        'g6six': r'\ca{T}(\varphi)=\ca{T_{\max}}\cos\varphi,\quad -30^\circ\leq\varphi\leq 30^\circ',
        # A4.G7
        'g7e': r'\tfrac12\,J\,(\ca{G}\,\ct{\omega})^2=\tfrac12\,(\ca{G^2}J)\,\ct{\omega}^2',
        'g7best': r'\ca{G^*}=\sqrt{\frac{J_{\text{load}}}{J}}=\sqrt{\frac{0.2}{5\cdot10^{-5}}}\approx\ca{63}',
        # A4.G8
        'g8willis': r'\frac{\omega_{\text{sun}}-\omega_{\text{carrier}}}{\omega_{\text{ring}}-\omega_{\text{carrier}}}=-\frac{Z_{\text{ring}}}{Z_{\text{sun}}}',
        # A4.G9
        'g9back': r'\eta_{\text{back}}=2-\frac{1}{\eta}',
        # A4.G10
        'g10rms': r'\cp{I_{\text{rms}}}=\sqrt{\frac{\sum I_i^2\,t_i}{\sum t_i}}',
    },
    'A4_part1_eq_',
)
