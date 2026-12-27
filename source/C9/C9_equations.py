"""Equations of lecture C9. First: export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"

    .venv/bin/python C9/C9_equations.py

Colours: teal = what is measured, violet = what is assumed or planned, orange = what the car does, green = other people."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib']
import start  # noqa: F401  goes to the main folder
from eq import render

b = lambda s: r'\begin{bmatrix}' + s + r'\end{bmatrix}'
render(
    {
        # main part
        'stop': r'\underbrace{\cs{v}\,\ct{T}}_{\text{reacting}}+\underbrace{\frac{\cs{v}^2}{2\,\ca{a}}}_{\text{braking}}',
        # G1
        'slip': r'\alpha_f=\ca{\delta}-\frac{v_y+a\,\omega}{v},\qquad \alpha_r=-\frac{v_y-b\,\omega}{v},\qquad F=C\,\alpha',
        'slipdyn': r'm\,(\dot v_y+v\,\omega)=F_f+F_r,\qquad I\,\dot\omega=a\,F_f-b\,F_r',
        'under': r'\ca{\delta}=\frac{L}{R}+K\,\frac{v^2}{R},\qquad K=\frac{m}{L}\Bigl(\frac{b}{C_f}-\frac{a}{C_r}\Bigr)',
        # G2
        'lane': r'\dot{\cs{e}}=v_y+v\,\cs{\theta},\qquad \dot{\cs{\theta}}=\omega-v\,\kappa',
        'lanectl': r'\ca{\delta}=-k_e\,\cs{e}-k_\theta\,\cs{\theta}+\ct{(L+K v^2)\,\kappa}',
        # G3
        'idm': r'\ca{\dot v}=a_0\Bigl[1-\Bigl(\frac{v}{\ct{v_0}}\Bigr)^4-\Bigl(\frac{s^{*}}{\cs{s}}\Bigr)^2\Bigr],\qquad s^{*}=\ct{s_0}+\max\Bigl(0,\,v\,\ct{T}+\frac{v\,\cs{\Delta v}}{2\sqrt{a_0 b_0}}\Bigr)',
        # G4
        'quintic': r'\ca{d}(t)=d_0+D\,(10u^3-15u^4+6u^5),\quad u=\frac{t}{T},\qquad \ddot d_{\max}=\frac{10}{\sqrt3}\,\frac{D}{T^2}',
        'price': r'J=k_1\!\int\!\dddot d^{\,2}\,dt+k_2\,T+k_3\,(d_T-\ct{d^{*}})^2',
        # G5
        'ttc': r'\text{time to collision}\;\ge\;\frac{\ca{v_{\text{we}}}+\ck{v_{\text{other}}}}{2\,\beta}+\varrho,\qquad \beta=3\ \text{m/s}^2,\ \varrho=1.5\ \text{s}',
        'wait': r'W=\frac{e^{\,q\,g}-1}{q}-g',
        'mobil': r'\ca{\Delta a_{\text{we}}}+p\,\bigl(\ck{\Delta a_{\text{new}}}+\ck{\Delta a_{\text{old}}}\bigr)>\Delta a_{\min},\qquad \ck{a_{\text{new}}}>-b_{\text{safe}}',
        # G6
        'bayes': r'P(\text{turn}\mid\cs{\text{signal}})=\frac{0.9\cdot 0.2}{0.9\cdot 0.2+0.05\cdot 0.8}=0.82',
        'minade': r'\text{error of the best of }K=\min_{k\le K}\ \frac1T\sum_{t=1}^{T}\bigl\|\ct{\hat x_k(t)}-\cs{x(t)}\bigr\|',
        # G7
        'rss': r'd_{\min}=\max\Bigl(0,\;v\,\varrho+\tfrac12 a_{+}\varrho^2+\frac{(v+\varrho\,a_{+})^2}{2\,b_{\min}}-\frac{\ck{v_{f}}^2}{2\,b_{\max}}\Bigr)',
        # G10
        'poisson': r'P(X\le x)=\sum_{k=0}^{x}\frac{\mu^k e^{-\mu}}{k!},\qquad \mu=\text{rate}\times\text{miles}',
        # G12
        'weight': r'\hat p=\frac1N\sum_{i=1}^{N}\underbrace{\frac{p(x_i)}{q(x_i)}}_{\text{weight}}\,\mathbf 1[\text{contact in ride }i]',
    },
    'C9_eq_',
)
