import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
render(
    {
        # B1_part1_eq_non: B1, part 1, slide 3
        'non': r'\dot x\,\sin\theta-\dot y\,\cos\theta=\ca{0}',
        # B1_part1_eq_v: B1, part 1, slide 5, topic B1.1
        'v': r'\cs{v}=\frac{\ca{v_R}+\ca{v_L}}{2}',
        # B1_part1_eq_w: B1, part 1, slide 5, topic B1.1
        'w': r'\ct{\omega}=\frac{\ca{v_R}-\ca{v_L}}{b}',
        # B1_part1_eq_r: B1, part 1, slide 5, topic B1.1
        'r': r'R=\frac{\cs{v}}{\ct{\omega}}',
        # B1_part1_eq_inv: not on a slide
        'inv': r'\ca{v_L}=\cs{v}-\frac{\ct{\omega}\,b}{2}\qquad \ca{v_R}=\cs{v}+\frac{\ct{\omega}\,b}{2}',
        # B1_part1_eq_ack: B1, part 1, slide 6, topic B1.1
        'ack': r'R=\frac{L}{\tan\ca{\delta}}',
        # B1_part1_eq_acknum: B1, part 1, slide 6, topic B1.1
        'acknum': r'\frac{2.7\,\text{m}}{\tan 35^\circ}=\ct{3.9\,\text{m}}',
        # B1_part1_eq_omni: B1, part 1, slide 8, topic B1.1
        'omni': b(r'\ca{w_1}\\ \ca{w_2}\\ \ca{w_3}')
        + '='
        + b(r'-\sin\alpha_1&\cos\alpha_1&d\\-\sin\alpha_2&\cos\alpha_2&d\\-\sin\alpha_3&\cos\alpha_3&d')
        + b(r'\cs{v_x}\\ \cs{v_y}\\ \ct{\omega}'),
        # B1_part1_eq_mec: B1, part 1, slide 9, topic B1.1
        'mec': b(r'\ca{w_{FL}}\\ \ca{w_{FR}}\\ \ca{w_{RL}}\\ \ca{w_{RR}}')
        + '='
        + b(r'1&-1&-k\\1&\;\;\,1&\;\;\,k\\1&\;\;\,1&-k\\1&-1&\;\;\,k')
        + b(r'\cs{v_x}\\ \cs{v_y}\\ \ct{\omega}'),
        # B1_part1_eq_step: B1, part 1, slide 14, topic B1.2
        'step': r'\begin{aligned}\ca{d}&=\tfrac12(d_L+d_R)&\qquad x&\leftarrow x+\ca{d}\,\cos(\theta+\tfrac12\ct{\Delta\theta})\\ \ct{\Delta\theta}&=\tfrac{1}{b}(d_R-d_L)& y&\leftarrow y+\ca{d}\,\sin(\theta+\tfrac12\ct{\Delta\theta})\\ &&\theta&\leftarrow\theta+\ct{\Delta\theta}\end{aligned}',
        # B1_part1_eq_side: B1, part 1, slide 17, topic B1.2
        'side': r'\text{side error}\approx \text{distance}\times\ca{\text{error of direction}}',
        # B1_part1_eq_sidenum: B1, part 1, slide 17, topic B1.2
        'sidenum': r'10\,\text{m}\cdot\tfrac{2^\circ\,\pi}{180^\circ}=\ca{35\,\text{cm}}',
        # B1_part1_eq_pp: B1, part 1, slide 25, topic B1.7
        'pp': r'\ca{\kappa}=\frac{2\,\cs{y}}{\ct{L}^2}',
        # B1_part1_eq_ppw: not on a slide
        'ppw': r'\ct{\omega}=v\,\ca{\kappa}',
        # B1_part1_eq_ppnum: B1, part 1, slide 25, topic B1.7
        'ppnum': r'\frac{2\cdot 0.10}{0.50^2}=\ca{0.8\,\tfrac{1}{\text{m}}}',
        # B1_part1_eq_side2: B1, part 1, slide 28, topic B1.7
        'side2': r'a_{\text{side}}=\ca{v}^2\kappa\quad\Rightarrow\quad \ca{v}=\sqrt{\frac{a_{\text{max}}}{\kappa}}',
        # B1_part1_eq_stan: B1, part 1, slide 29, topic B1.7
        'stan': r'\ca{\delta}=\ct{\psi}+\arctan\frac{k\,\cs{e}}{v}',
        # B1_part1_eq_mppi: B1, part 1, slide 30, topic B1.7
        'mppi': r'\ct{w_i}=\frac{e^{-\ca{S_i}/\lambda}}{\sum_j e^{-\ca{S_j}/\lambda}}\qquad u=\sum_i \ct{w_i}\,u_i',
        # B1_part1_eq_look: B1, part 1, slide 27, topic B1.7
        'look': r'\ct{L}=L_0+\cs{t}\cdot v',
    },
    'B1_part1_eq_',
)
render(
    {
        # B1_part2_eq_cot: B1, part 2
        'cot': r'\text{cost of transport}=\frac{\ca{E}}{m\,g\,\cs{d}}',
        # B1_part2_eq_pend: B1, part 2, topic B1.3
        'pend': r'\ddot x=\frac{g}{h}\,(x-\ca{p})',
        # B1_part2_eq_cap: B1, part 2, topic B1.3
        'cap': r'\ca{p}=x+\cs{v}\sqrt{\frac{h}{g}}',
        # B1_part2_eq_tilt: B1, part 2, topic B1.4
        'tilt': r'a=g\,\tan\ca{\theta}',
        # B1_part2_eq_pow: B1, part 2, topic B1.4
        'pow': r'P=\sqrt{\frac{(m\,g)^3}{2\,\rho\,\ca{A}}}',
        # B1_part2_eq_press: B1, part 2, topic B1.5
        'press': r'\text{pressure}=\frac{m\,g}{\ca{A}}',
        # B1_part2_eq_hand: B1, part 2, topic B1.6
        'hand': r'\sqrt{2.0^2+\ca{2.8}^2}=\ca{3.4\,\text{cm}}',
        # B1_part2_eq_hand1: B1, part 2, topic B1.6
        'hand1': r'0.8\,\text{m}\cdot\tfrac{2^\circ\pi}{180^\circ}=\ca{2.8\,\text{cm}}',
        # B1_part2_eq_cas: B1, part 2
        'cas': r'\ca{e}=\frac{0.12\cdot 5\;/\;0.5}{K_{\text{position}}\,K_{\text{speed}}}=\frac{1.2}{1.2\cdot2.5}=\ca{0.40\,\text{m}}',
    },
    'B1_part2_eq_',
)
