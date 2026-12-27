"""Equations of lecture A6. First: export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"

    .venv/bin/python A6/A6_equations.py

Colours: P orange, I teal, D violet, weight green, limits and motor amber, friction grey. k is the strength of all corrections."""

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
        'three': r'\tau=k\,\bigl(\ca{K_p\,e}+\cs{K_i\,S}-\ct{K_d\,\dot q}\bigr)+\ck{\text{weight of the arm}}',
        'stiff': r'\ca{K_p}\;>\;\ck{m\,g\,c}=1.2\cdot 9.81\cdot 0.30=3.53\ \text{Nm per rad}',
        'hold': r'\ck{7.65}\,\cos(45^\circ)=5.41\ \text{Nm}\;<\;\cp{7\ \text{Nm}}',
        # G1
        'motion': r'J\,\ddot q=\ca{\tau}-\cg{b\,\dot q}-\ck{m\,g\,c\,\cos q}',
        'ss': r'x=' + b(r'q-q^{*}\\ \dot q') + r',\qquad \dot x=A\,x+B\,\ca{u},\qquad A=' + b(r'0&1\\ \ck{\dfrac{m g c\,\sin q^{*}}{J}}&\cg{-\dfrac{b}{J}}') + r',\quad B=' + b(r'0\\ \dfrac{1}{J}'),
        'cart': r'\frac{d}{dt}' + b(r'x\\ \theta\\ \dot x\\ \dot\theta') + r'=' + b(r'0&0&1&0\\0&0&0&1\\0&-1.96&0&0\\0&\ca{23.5}&0&0') + b(r'x\\ \theta\\ \dot x\\ \dot\theta') + r'+' + b(r'0\\0\\1\\-2') + r'u',
        # G2
        'char': r'J\,s^3+(k\,\ct{K_d}+\cg{b})\,s^2+k\,\ca{K_p}\,s+k\,\cs{K_i}=0',
        'mode': r's=\sigma+i\,\omega\quad\Rightarrow\quad e^{\sigma t}\bigl(a\cos\omega t+b\sin\omega t\bigr)',
        'zoh': r'\Phi=' + b(r'e^{AT}&0\\ 1\;\;0&0') + r'-' + b(r'\Gamma\\ 0') + r'\begin{bmatrix}\ca{K_p}+\dfrac{\ct{K_d}}{T}&0&-\dfrac{\ct{K_d}}{T}\end{bmatrix},\qquad \Gamma=\int_0^T\! e^{A\sigma}B\,d\sigma',
        # G3
        'open': r'L(s)=\frac{k\,\bigl(\ca{K_p}+\cs{K_i}/s+\ct{K_d}\,s\bigr)\,\cp{e^{-s\,\tau}}}{J s^2+b\,s},\qquad \text{Sens}(s)=\frac{1}{1+L(s)}',
        'integral': r'\int_0^{\infty}\ln\bigl|\text{Sens}(i\omega)\bigr|\,d\omega=\pi\sum_{j}\operatorname{Re}(p_j)',
        # G4
        'ctrb': r'\mathcal C=\bigl[\,B\;\;AB\;\;A^2B\;\;A^3B\,\bigr],\qquad \operatorname{rank}\mathcal C=4',
        'obsv': r'\mathcal O=' + b(r'C\\CA\\CA^2\\CA^3') + r',\qquad \operatorname{rank}\mathcal O=4',
        'twop': r'\ddot\theta_1=\frac{g\,\theta_1-a}{l_1},\qquad \ddot\theta_2=\frac{g\,\theta_2-a}{l_2}',
        # G5
        'V': r'V=\tfrac12\,J\,\dot q^2+U(q),\qquad U(q)=-\!\int_{q^{*}}^{q}\Bigl[\cp{\operatorname{sat}}\bigl(\ca{K_p}(q^{*}\!-s)+\ck{W\cos s}\bigr)-\ck{W\cos s}\Bigr]ds',
        'Vdot': r'\dot V=\dot q\,\Bigl[\cp{\operatorname{sat}}(w-\ct{K_d\,\dot q})-\cp{\operatorname{sat}}(w)\Bigr]-\cg{b\,\dot q^2}\;\le\;0',
        # G6
        'cost': r'\int_0^\infty\bigl(x^{\mathsf T}\ct{Q}\,x+\ca{R}\,u^2\bigr)dt\;\to\;\min\quad\Rightarrow\quad u=-K\,x,\quad K=\ca{R}^{-1}B^{\mathsf T}X',
        'are': r'A^{\mathsf T}X+X A-X B\,\ca{R}^{-1}B^{\mathsf T}X+\ct{Q}=0',
        'circle': r'\bigl|1+K(i\omega I-A)^{-1}B\bigr|\;\ge\;1',
        # G7
        'taumax': r'\tau_{\max}=\frac{1}{\omega}\arctan\frac{\ct{K_d}\,\omega}{\ca{K_p}},\qquad \omega^2=\frac{\ct{K_d}^2+\sqrt{\ct{K_d}^4+4J^2\ca{K_p}^2}}{2J^2}',
        'unstable': r'\ddot\theta=r^2\,\theta-a\quad\Rightarrow\quad \tau<\frac{\sqrt2}{r},\qquad\text{stick: } l>\tfrac34\,g\,\tau^2',
        'gain': r'\Delta\ \text{stable},\qquad \sup_{\omega}\;\bigl|\Delta(i\omega)\bigr|\cdot\Bigl|\frac{L(i\omega)}{1+L(i\omega)}\Bigr|<1',
    },
    'A6_eq_',
)
