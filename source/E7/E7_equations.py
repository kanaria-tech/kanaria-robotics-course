"""Equations of lecture E7. First: export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"

    .venv/bin/python E7/E7_equations.py

Colours: person and muscles teal, motor orange, computer violet, weight green, the bare arm grey."""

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
        'elbow': r'\cs{14.7}\cdot 0.16+\cp{19.6}\cdot 0.33=8.8\ \text{Nm}',
        'skin': r'\ca{F}=\frac{\ca{4.86\ \text{Nm}}}{0.20\ \text{m}}=24\ \text{N}',
        'share': r'\ca{\text{motor}}=\frac{\ct{\text{share}}}{1-\ct{\text{share}}}\cdot\cs{\text{muscle}}',
        'needed': r'\ct{\text{next share}}=\min\bigl(0.85,\ 0.85\cdot\ct{\text{share}}+0.02\cdot\max(0,\ \text{missing}-10)\bigr)',
        'tip': r'\ca{\text{tip}}=\cs{\text{hand}}\cdot\frac{\text{inside}}{\text{outside}}=10\ \text{mm}\cdot\frac{200}{300}=6.7\ \text{mm}',
        # G1
        'rcm': b(r'\ca{J_{\text{tip}}(q)}\\ n^{T}\ck{J_{\text{hole}}(q)}') + r'\,\dot q=' + b(r'\ca{v^{*}+K_t\,e_{\text{tip}}}\\ \ck{K_h\,e_{\text{hole}}}'),
        'null': r'\dot q=J^{+}\,\dot x+\bigl(I-J^{+}J\bigr)\,z',
        # G2
        'low': r'H(f)=\frac{1}{\bigl(1+i\,f/f_c\bigr)^2},\qquad |H(f)|=\frac{1}{1+(f/f_c)^2}',
        'lag': r'T_{\text{lag}}\approx\frac{2}{2\pi f_c},\qquad f_c=4\ \text{Hz}:\ 80\ \text{ms}',
        # G3
        'hand': r'\cs{m\,\ddot x+b\,\dot x+k\,x}=-\ca{K\,x(t-T)}',
        'always': r'\ca{K}<\min_{\omega}\bigl|\cs{k-m\,\omega^{2}+i\,b\,\omega}\bigr|\ \Rightarrow\ \text{calm for every }T',
        # G4
        'amp': r'\ca{\tau_{\text{motor}}}=\frac{\ct{\sigma}}{1-\ct{\sigma}}\;\cs{\tau_{\text{muscle}}}\ \Rightarrow\ \tau=\frac{1}{1-\ct{\sigma}}\;\cs{\tau_{\text{muscle}}}',
        'imp': r'\ca{\tau}=K\,(q^{*}-q)-D\,\dot q',
        'adm': r'M\,\dot v^{*}+B\,v^{*}=\cs{F}',
        # G5
        'learn': r'\ca{r_{n+1}}=f_r\,\ca{r_n}+g_r\,e_n,\qquad \cs{u_{n+1}}=f_u\,\cs{u_n}+g_u\,e_n,\qquad e_n=1-\cs{u_n}-\ca{r_n}',
        'steady': r'\ca{r}=\frac{g_r}{1-f_r}\,e,\qquad \cs{u}=\frac{g_u}{1-f_u}\,e,\qquad e=\frac{1}{1+\frac{g_r}{1-f_r}+\frac{g_u}{1-f_u}}\quad(f_r,f_u<1)',
        # G6
        'mean': r'A_k=\frac{1}{N}\sum_{i=1}^{N}\cs{|s_{k,i}|},\quad x_k=\log(A_k+0.02),\quad \text{grip}=\arg\max_{c}\bigl(w_c^{T}x+b_c\bigr)',
        # G8
        'slide': r'\Delta(q)\approx a\,(\sin q-\sin q_0)+b\,(\cos q_0-\cos q)',
        # G9
        'pair': r's_d^{2}=s_1^{2}+s_2^{2}-2\,\ct{\rho}\,s_1 s_2',
        'cross': r'y=\mu+\cg{\text{person}}+\ct{\text{order}}+\cs{\text{sleeve}}+\ca{\text{carry-over}}+\text{chance}',
        'ci': r'\bar d\;\pm\;t_{n-1}\,\frac{s}{\sqrt n},\qquad \text{smallest } n \text{ with } t_{n-1}\,\frac{s}{\sqrt n}\le h',
        'next': r'\bar d\;\pm\;t_{n-1}\,s\,\sqrt{1+\frac1n}',
    },
    'E7_eq_',
)
