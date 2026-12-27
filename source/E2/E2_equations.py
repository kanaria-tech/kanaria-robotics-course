import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from eq import render

render(
    {
        # E2_eq_cost: E2, slide 14, topic E2.2
        'cost': r'\text{cost of a way}=\underbrace{\text{lost time}}_{\text{the robot}}+\;\ct{\text{POLITE}}\cdot\underbrace{\sum_{\text{people}}\int \ca{\text{discomfort}}\;dt}_{\text{everybody else}}',
        # E2_eq_disc: E2, slide 14, topic E2.2
        'disc': r'\ca{\text{discomfort}}=\max\!\left(0,\;1-\frac{\cs{\text{gap}}}{\text{room}}\right)\cdot\left(0.5+\ca{\text{speed}}\right)',
        # E2_eq_leg: E2, slide 8, topic E2.1
        'leg': r'P(\ca{\text{goal}}\mid \cs{\text{path so far}})\;\propto\;e^{-(\cs{\text{way so far}}\,+\,\text{way still to go}\,-\,\text{direct way})/s}\;P(\ca{\text{goal}})',
        # the same, short, for E2.G2
        'legshort': r'P(\ca{\text{goal}}\mid \cs{\text{path}})\;\propto\;e^{-\cs{\Delta}/s}\;P(\ca{\text{goal}})',
        # E2_eq_trust: E2, slide 11, topic E2.1
        'trust': r'\text{trust}=\frac{\ck{\text{good}}+1}{\ck{\text{good}}+5\cdot\ca{\text{bad}}+2}',
        # E2_eq_cv: E2, slide 16, topic E2.2
        'cv': r'\ca{\mathbf{x}}(t+\Delta t)=\mathbf{x}(t)+\cs{\mathbf{v}}\,\Delta t',
        # E2_eq_wer: E2, slide 25, topic E2.3
        'wer': r'\text{word error rate}=\frac{\ca{\text{wrong}}+\ca{\text{missing}}+\ca{\text{extra}}}{\text{words that were said}}',
        # E2_eq_wernum: E2, slide 25, topic E2.3
        'wernum': r'\frac{1+1+1}{8}=\ca{37.5\%}',
        # E2_eq_chain: not on a slide
        'chain': r'0.98\cdot 0.95\cdot 0.92\cdot 0.96\cdot 0.95=\ca{0.78}',
        # E2_eq_snr: E2, slide 26, topic E2.3
        'snr': r'\text{level}(r)=60\,\text{dB}-20\log_{10}\frac{r}{1\,\text{m}}',
        # E2_eq_fuse: E2, slide 28, topic E2.3
        'fuse': r'P(\ca{\text{book}}\mid\cs{\text{finger}},\ct{\text{words}})\;\propto\;\cs{P(\text{finger}\mid\text{book})}\cdot\ct{P(\text{words}\mid\text{book})}',
        # E2_eq_ask: E2, slide 29, topic E2.3
        'ask': r'(1-p)\cdot\ca{C_{\text{wrong}}}\;>\;\cs{C_{\text{ask}}}\quad\Rightarrow\quad\text{ask}',
        # E2_eq_asknum: E2, slide 29, topic E2.3
        'asknum': r'p<1-\frac{\cs{5\,\text{s}}}{\ca{60\,\text{s}}}=0.92',
        # E2_eq_blend: E2, slide 33, topic E2.4
        'blend': r'\ca{u}=(1-\ct{\alpha})\,\cs{u_{\text{person}}}+\ct{\alpha}\,u_{\text{robot}}',
        # E2_eq_goal: E2, slide 34, topic E2.4
        'goal': r'P(\ca{g}\mid\cs{u})\;\propto\;e^{\,k\cos(\text{angle between }\cs{u}\text{ and }\ca{g})}\;P(\ca{g})',
        # E2_eq_wall: E2, slide 37, topic E2.4
        'wall': r'F=\ct{k}\,\cs{x}\quad(\text{only inside the wall}),\qquad \ct{k}<\frac{2\,b}{T}',
        # E2_eq_fan: E2, slide 36, topic E2.4
        'fan': r'\text{robots per person}\approx\frac{\cs{\text{time alone}}}{\ca{\text{time with help}}}+1',
        # E2_eq_scale: E2, slide 43, topic E2.5
        'scale': r'\ca{\text{tip}}=\frac{\text{smooth}(\cs{\text{hand}})}{\ct{5}}',
        # E2_eq_modes: E2, slide 40, topic E2.5
        'modes': r'\left\lceil\frac{6\text{ directions}+1\text{ gripper}}{2\text{ per stick}}\right\rceil=\ca{4\text{ modes}}',
        # E2_eq_help: E2, slide 41, topic E2.5
        'help': r'\text{help}_{n+1}=\ct{f}\cdot\text{help}_n+\cs{g}\cdot|\ca{\text{error}}_n|',
        # E2_eq_twenty: not on a slide
        'twenty': r'1-0.95^{20}=\ca{64\%}',
        # E2_eq_sus: E2, slide 50, topic E2.6
        'sus': r'\text{SUS}=2.5\cdot\Bigl(\sum_{\text{odd}}(x_i-1)+\sum_{\text{even}}(5-x_i)\Bigr)',
        # E2_eq_arm: not on a slide
        'arm': r'3\,\text{m}\cdot\tan 8^\circ=\ca{42\,\text{cm}}',
        # ── Go deeper, December 2026
        # E2.G1: comfort zone as a bell with different widths
        'zone': r'\ca{c}(\cs{x},\cs{y})=\exp\!\left(-\frac12\left[\left(\frac{\cs{x}}{\sigma_x}\right)^{2}+\left(\frac{\cs{y}}{\sigma_{\text{side}}}\right)^{2}\right]\right)',
        # E2.G2: a path is good when the goal can be guessed early
        'legscore': r'\text{path}^{*}=\arg\max_{\text{path}}\;\frac{\int P(\ca{\text{goal}}\mid\cs{\text{path so far}})\,f(t)\,dt}{\int f(t)\,dt}\;-\;\lambda\cdot\text{length}',
        # E2.G3: velocity obstacle and the half-plane of ORCA
        'vo': r'\ca{VO}=\{\,\cs{\mathbf v}\;:\;\lVert\mathbf p-(\cs{\mathbf v}-\mathbf v_{\text{person}})\,t\rVert\le r\ \text{ for some } t\in[0,\tau]\,\}',
        'orca': r'\left(\cs{\mathbf v}-\left(\mathbf v_{\text{robot}}+\ct{\tfrac12}\,\mathbf u\right)\right)\cdot\mathbf n\;\ge\;0',
        # E2.G4: who does which part, and the nested problem
        'share': r'\text{distance}=(1-\ct{c})\,d+\ca{r}\,d',
        'game': r'\cs{u_R^{*}}=\arg\max_{\cs{u_R}}\;R_R\bigl(x,\cs{u_R},\ca{u_H^{*}}(x,\cs{u_R})\bigr),\qquad \ca{u_H^{*}}(x,\cs{u_R})=\arg\max_{\ca{u_H}}\;R_H(x,\cs{u_R},\ca{u_H})',
        'door': r'-5\,p+0\,(1-p)=-1\,p-2\,(1-p)\;\;\Rightarrow\;\;p=\ca{\tfrac13}',
        # E2.G6: edit distance
        'edit': r'D_{i,j}=\min\begin{cases}D_{i-1,j}+1&\text{missing}\\D_{i,j-1}+1&\text{extra}\\D_{i-1,j-1}+[\,\text{words differ}\,]&\text{same or wrong}\end{cases}',
        # E2.G8: conformal prediction
        'conf': r'\ct{\hat q}=\text{the }\lceil (n+1)(1-\varepsilon)\rceil\text{-th smallest of the }n\text{ scores}',
        'confset': r'\ca{\text{set}}=\{\,\text{answers with }1-\cs{p}\le\ct{\hat q}\,\}',
        'confcov': r'1-\varepsilon\;\le\;P(\text{right answer}\in\ca{\text{set}})\;\le\;1-\varepsilon+\frac{1}{n+1}',
        # E2.G9: the best action for all possible goals
        'hind': r'\ca{a^{*}}=\arg\min_{\ca{a}}\;\sum_{g}\ct{P(g)}\;Q_g(x,\ca{a})',
        # E2.G11: condition for a passive wall
        'pass': r'b\;>\;\frac{\ct{K}\,T}{2}+|B|',
        # E2.G13: size of an effect and its interval
        'tint': r'\bar d\pm t_{n-1}\,\frac{s_d}{\sqrt n}=0.92\pm2.20\cdot\frac{1.00}{\sqrt{12}}',
        'dz': r'd_z=\frac{\bar d}{s_d}=\frac{0.92}{1.00}',
    },
    'E2_eq_',
)
