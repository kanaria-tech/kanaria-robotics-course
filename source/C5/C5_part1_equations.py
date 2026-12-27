"""Equations of C5, part 1. Needs LaTeX: export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH" on the Mac of the author"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from eq import render

render(
    dict(
        # main slides
        sum=r'\ca{f}=\cs{g}+\ct{h}',
        adm=r'0\;\le\;\ct{h}\;\le\;\text{true rest of the way}',
        dwa=r'\text{score}=\ct{a}\cdot\text{progress}+\cs{b}\cdot\text{distance}+\ca{c}\cdot\text{speed}',
        stop=r's=\cs{v\,t}+\frac{\ca{v^2}}{2\,a}',
        # C5.G2
        admn=r'0\;\le\;\ct{h(n)}\;\le\;h^{*}(n)',
        cons=r"\ct{h(n)}\;\le\;\cs{c(n,n')}+\ct{h(n')}",
        mono=r"f(n')=g(n)+\cs{c(n,n')}+\ct{h(n')}\;\ge\;g(n)+\ct{h(n)}=f(n)",
        # C5.G3
        bound=r'C^{*}\;\le\;C\;\le\;\ca{w}\,C^{*}',
        # C5.G6
        prob=r'P(\text{no way after }n\text{ attempts})\;\le\;\ct{a}\,e^{-\cs{b}\,n}',
        # C5.G7
        rad=r'r_n=\min\!\left\{\ca{\gamma}\left(\frac{\log n}{n}\right)^{\!1/\ct{d}},\;\cs{\eta}\right\}',
        gam=r'\ca{\gamma}\;>\;\left(2\Big(1+\frac1{\ct{d}}\Big)\,\frac{\mu(X_{\text{free}})}{\zeta_{\ct{d}}}\right)^{\!1/\ct{d}}',
        gamn=r'\ca{\gamma}>\sqrt{3\cdot\frac{59.0}{\pi}}=\ca{7.5}',
        # C5.G9
        vadm=r'v\;\le\;\sqrt{2\,\ca{a_b}\,\cs{d(v,\omega)}}',
        vwin=r'|v-v_0|\le \ca{a}\,\ct{\Delta t},\quad |\omega-\omega_0|\le \ca{\alpha}\,\ct{\Delta t}',
        smooth=r'G(v,\omega)=\sigma\big(\ct{a}\cdot\text{heading}+\cs{b}\cdot\text{dist}+\ca{c}\cdot\text{velocity}\big)',
    ),
    'C5_part1_eq_',
)
