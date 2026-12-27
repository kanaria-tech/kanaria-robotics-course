"""Equations of deck E1_1 that are not shared with part 2 (those are in E1_shared_equations.py).

python3 E1/E1_part1_equations.py      needs the TeX of the course on the PATH, see docs/HOWTO.md
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    {
        # ---- E1.G1 consensus on graphs
        'lap': r'L \;=\; \ct{D}-\cs{A} \;=\; \begin{pmatrix} \ct{2}&\cs{-1}&0&\cs{-1}\\ \cs{-1}&\ct{2}&\cs{-1}&0\\ 0&\cs{-1}&\ct{2}&\cs{-1}\\ \cs{-1}&0&\cs{-1}&\ct{2} \end{pmatrix}',
        'round': r'x_{k+1} \;=\; \left(I-\ca{\varepsilon} L\right) x_k',
        'rho': r'\rho \;=\; \max\left(\,|1-\ca{\varepsilon}\,\cs{\lambda_2}|,\; |1-\ca{\varepsilon}\,\ct{\lambda_n}|\,\right)',
        'best': r'\ca{\varepsilon^{*}} \;=\; \frac{2}{\cs{\lambda_2}+\ct{\lambda_n}}',
        'metro': r'w_{ij} \;=\; \frac{1}{1+\max(d_i,\,d_j)}',
        # ---- E1.G2 one-way links
        'left': r'\cs{q}^{\mathsf T} L = 0,\quad \textstyle\sum_i \cs{q_i}=1 \qquad\Rightarrow\qquad x_i(\infty) \;=\; \sum_j \cs{q_j}\, x_j(0)',
        'push': r's \leftarrow P\,s,\qquad w \leftarrow P\,w,\qquad x_i \;=\; \frac{s_i}{w_i}',
        # ---- E1.G4 range and air time
        'conn': r'r \;=\; \sqrt{\frac{F\,(\ln n + c)}{\pi\, n}} \qquad\Rightarrow\qquad \text{Pr(one piece)} \;\to\; e^{-e^{-c}}',
        'cap': r'\text{messages per robot} \;\sim\; \frac{1}{\sqrt{n \ln n}}',
        # ---- E1.G6 formations, rows, shows
        'tf': r'\frac{X_i(s)}{X_{i-1}(s)} \;=\; \cs{G(s)} \;=\; \frac{(k_v s + k_x)\,e^{-\ca{\tau} s}}{s^2 + (k_v s + k_x)\,e^{-\ca{\tau} s}}',
        'swap': r'\left(s_i-s_j\right)\cdot\left(g_i-g_j\right) \;\ge\; 0',
        'gap': r'\left|(1-t)\,\cs{a} + t\,\ca{b}\right|^2 \;=\; (1-t)^2|\cs{a}|^2 + 2t(1-t)\,\cs{a}\cdot\ca{b} + t^2|\ca{b}|^2 \;\ge\; \tfrac{1}{2}\min\left(|\cs{a}|^2,|\ca{b}|^2\right)',
        # ---- E1.G7 one transformation
        'room': r'\sigma_{\text{room}} \;\approx\; \sqrt{2\,\sigma_p^2 + \left(\ca{d}\,\cs{\sigma_\theta}\right)^2}',
        'pgo': r'\min_{T}\;\sum_{r}\;\cs{\sum_{(i,j)\in r} \left\|e_{ij}(T)\right\|^2} \;+\; \ca{\sum_{\text{between robots}} \left\|e_{ij}(T)\right\|^2}',
        # ---- E1.G8 a team that is too sure
        'corr': r'\operatorname{var}(\bar z) \;=\; \sigma^2\left(\frac{1}{n} + \left(1-\frac{1}{n}\right)\ca{\rho}\right)',
        'ci': r'P^{-1} = \ca{\omega}\,P_A^{-1} + (1-\ca{\omega})\,P_B^{-1} \qquad P^{-1}x = \ca{\omega}\,P_A^{-1}x_A + (1-\ca{\omega})\,P_B^{-1}x_B',
        # ---- E1.G9 learning in teams
        'pg': r'\nabla_{\theta_i} J_i \;=\; \mathbb{E}\left[\nabla_{\theta_i}\log\,\cs{\pi_i(a_i\mid o_i)}\;\ct{A(s,\,a_1,\ldots,a_n)}\right]',
        'vdn': r'Q_{\text{team}} \;=\; \sum_i \cs{Q_i(o_i,a_i)} \qquad\text{or}\qquad \frac{\partial Q_{\text{team}}}{\partial \cs{Q_i}} \;\ge\; 0',
        'coma': r'A_i \;=\; Q(s,a) - \sum_{a^{\prime}} \cs{\pi_i(a^{\prime}\mid o_i)}\; Q\left(s,(a_{-i},\ca{a^{\prime}})\right)',
        'shap': r'\varphi_i \;=\; \sum_{S \not\ni i} \frac{|S|!\,(n-|S|-1)!}{n!}\,\left[\,v(S\cup\{i\})-v(S)\,\right]',
        # ---- E1.G10 strangers
        'xp': r'\text{cross-play} \;=\; \frac{1}{m(m-1)} \sum_{i\neq j} J\left(\cs{\pi^A_i},\,\ca{\pi^B_j}\right)',
    },
    'E1_part1_eq_',
)
