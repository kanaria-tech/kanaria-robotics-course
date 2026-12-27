import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # D1_part1_eq_back: D1, part 1, slide 5, topic D1.1
        'back': r'\ca{X}=\frac{(u-u_0)\,\cs{Z}}{f}\qquad \ca{Y}=\frac{(v-v_0)\,\cs{Z}}{f}',
        # D1_part1_eq_backnum: D1, part 1, slide 5, topic D1.1
        'backnum': r'\ca{X}=\frac{(480-320)\cdot\cs{0.90\,\text{m}}}{594}=\ca{0.24\,\text{m}}',
        # D1_part1_eq_plane: D1, part 1, slide 8, topic D1.1
        'plane': r'\bigl|\,\ct{n}\cdot p-\ct{d}\,\bigr|<6\,\text{mm}',
        # D1_part1_eq_tries: not on a slide
        'tries': r'\text{chance per try}=\ca{w}^3',
        # D1_part1_eq_triesn: D1, part 1, slide 9, topic D1.1
        'triesn': r'0.79^3\approx\ca{0.49}\qquad 1-(1-0.49)^{15}>\ca{0.9999}',
        # D1_part1_eq_chain: D1, part 1, slide 18, topic D1.4
        'chain': r'T_{\text{base,cup}}=\ck{T_{\text{base,hand}}}\;\ca{X}\;\cs{T_{\text{camera,cup}}}',
        # D1_part1_eq_axxb: D1, part 1, slide 21, topic D1.4
        'axxb': r'\ck{A}\;\ca{X}=\ca{X}\;\cs{B}',
        # D1_part1_eq_stay: D1, part 1, slide 20, topic D1.4
        'stay': r'\ck{T_i}\,\ca{X}\,\cs{B_i}=\ck{T_j}\,\ca{X}\,\cs{B_j}',
        # D1_part1_eq_deg: D1, part 1, slide 19, topic D1.4
        'deg': r'500\,\text{mm}\cdot\tan 1^\circ=\ca{8.7\,\text{mm}}',
        # D1_part1_eq_icp: D1, part 1, slide 26, topic D1.5
        'icp': r'\min_{\ca{R},\,\ca{t}}\;\sum_i\bigl\|\,\ca{R}\,\cs{p_i}+\ca{t}-\ct{q_i}\,\bigr\|^2',
        # D1_part1_eq_icpl: D1, part 1, slide 28, topic D1.5
        'icpl': r'\min_{\ca{R},\,\ca{t}}\;\sum_i\bigl(\,(\ca{R}\,\cs{p_i}+\ca{t}-\ct{q_i})\cdot\ct{n_i}\,\bigr)^2',
        # D1_part1_eq_svd: D1, part 1, slide 26, topic D1.5
        'svd': r'\cs{P}^{\!\top}\ct{Q}=U\,\Sigma\,V^{\!\top}\qquad \ca{R}=V\,U^{\!\top}\qquad \ca{t}=\ct{\bar q}-\ca{R}\,\cs{\bar p}',
        # D1_part1_eq_score: D1, part 1, slide 33, topic D1.6
        'score': r'\text{score}=\cs{\text{picture}}\cdot\ct{\text{words}}',
        # D1_part1_eq_add: D1, part 1, slide 33, topic D1.6
        'add': r'\ct{\text{violet cup}}\approx\ct{\text{violet}}+\ct{\text{cup}}',
    },
    'D1_part1_eq_',
)
render(
    {
        # D1_part2_eq_cone: D1, part 2, slide 6, topic D1.2
        'cone': r'\tan\ct{\alpha}=\cs{\mu}',
        # D1_part2_eq_conen: D1, part 2, slide 6, topic D1.2
        'conen': r'\mu=0.5\;\;\Rightarrow\;\;\ct{\alpha}=\ca{26.6^\circ}',
        # D1_part2_eq_anti: D1, part 2, slide 7, topic D1.2
        'anti': r'\ca{\beta_1}<\ct{\alpha}\quad\text{and}\quad\ca{\beta_2}<\ct{\alpha}',
        # D1_part2_eq_force: not on a slide
        'force': r'\ca{F}\ge\frac{m\,(g+a)}{2\,\cs{\mu}}',
        # D1_part2_eq_forcen: not on a slide
        'forcen': r'\frac{0.35\cdot(9.8+5)}{2\cdot0.5}\approx\ca{5.2\,\text{N}}',
        # D1_part2_eq_twist: D1, part 2, slide 9, topic D1.2
        'twist': r'\ck{\tau}=m\,g\,\ca{d}',
        # D1_part2_eq_twistn: D1, part 2, slide 9, topic D1.2
        'twistn': r'0.7\cdot9.8\cdot0.102\approx\ca{0.70\,\text{Nm}}',
        # D1_part2_eq_seven: D1, part 2, slide 4
        'seven': r'(\ca{x},\,\ca{y},\,\ca{z},\;\ct{\text{three angles}},\;\cs{\text{width}})',
        # D1_part2_eq_post: D1, part 2, slide 14, topic D1.3
        'post': r'\ct{T_{\text{base,hand}}}=\cs{T_{\text{base,cup}}}\;\ck{T_{\text{cup,hand}}}',
        # D1_part2_eq_fin: not on a slide
        'fin': r'\text{score}=\ck{\text{both sides fit}}-\ca{\text{distance to the heavy middle}}-\ct{\text{risk}}',
    },
    'D1_part2_eq_',
)
