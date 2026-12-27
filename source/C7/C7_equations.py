"""Equations of lecture C7. First: export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"

    .venv/bin/python C7/C7_equations.py

Colours: push and turn (u) orange, place and speed (x) teal, points to the end (V) violet, waiting and time amber, floor and limits green."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib']
import start  # noqa: F401  goes to the main folder
from eq import render

T = r'^{\!\top}'
render(
    {
        # main part
        'straight': r'\cp{T}=\sqrt[4]{\,36\cdot\frac{\ca{c}}{\cp{w}}\cdot d^{\,2}\,}',
        'grip': r'\ca{a}\;\le\;\ck{\mu}\cdot g',
        'stop': r's=\frac{v^2}{2\,\ca{a}}',
        # G1
        'problem': r'\min_{\ca{u_0,\dots,u_{N-1}}}\;\sum_{k=0}^{N-1}\ell(\cs{x_k},\ca{u_k})\,\Delta t\;+\;\ct{\ell_N}(\cs{x_N})\qquad\text{so that}\quad \cs{x_{k+1}}=f(\cs{x_k},\ca{u_k}),\quad \ck{h(\cs{x_k},\ca{u_k})\le 0}',
        'sum': r'J(\cp{T})=\cp{w\,T}+\ca{c}\int_0^{T}\!\ca{a}^2\,dt=\cp{w\,T}+\frac{12\,\ca{c}\,d^2}{\cp{T}^3},\qquad \frac{dJ}{dT}=w-\frac{36\,c\,d^2}{T^4}=0',
        'kkt': r'\nabla J(\ca{u})+\ck{\mu}\,\nabla h(\ca{u})=0,\qquad \ck{\mu}\ge 0,\qquad h(\ca{u})\le 0,\qquad \ck{\mu}\,h(\ca{u})=0',
        # G2
        'adjoint': r'\ct{\lambda_N}=\frac{\partial \ell_N}{\partial \cs{x}},\qquad \ct{\lambda_k}=\frac{\partial \ell}{\partial \cs{x_k}}\Delta t+A_k' + T + r'\ct{\lambda_{k+1}},\qquad \frac{\partial J}{\partial \ca{u_k}}=\frac{\partial \ell}{\partial \ca{u_k}}\Delta t+B_k' + T + r'\ct{\lambda_{k+1}}',
        'gauss': r'J=\sum_i r_i(\ca{u})^2\quad\Rightarrow\quad \nabla J=2\sum_i r_i\nabla r_i,\qquad \nabla^2 J\approx 2\sum_i \nabla r_i\,\nabla r_i' + T,
        # G3
        'qp': r'\min_{\ca{u}}\;\tfrac12\,\ca{u}' + T + r'H\,\ca{u}+q' + T + r'\ca{u}\qquad\text{so that}\qquad \ck{l\;\le\;C\,\ca{u}\;\le\;h}',
        'admm': r'\ca{u}\leftarrow(H+\rho C' + T + r'C)^{-1}\bigl(C' + T + r'(\rho z-\ck{y})-q\bigr),\qquad z\leftarrow \text{cut}\bigl(C\ca{u}+\ck{y}/\rho\bigr),\qquad \ck{y}\leftarrow \ck{y}+\rho\,(C\ca{u}-z)',
        # G4
        'trap': r'\cs{x_{k+1}}-\cs{x_k}=\frac{h}{2}\,\bigl[f(\cs{x_k},\ca{u_k})+f(\cs{x_{k+1}},\ca{u_{k+1}})\bigr]',
        # G5
        'bellman': r'\ct{V_k}(\cs{x})=\min_{\ca{u}}\Bigl[\,\ell(\cs{x},\ca{u})\,\Delta t+\ct{V_{k+1}}\bigl(f(\cs{x},\ca{u})\bigr)\Bigr]',
        'riccati': r'\begin{array}{l}K_k=(R+B' + T + r'\ct{P_{k+1}}B)^{-1}B' + T + r'\ct{P_{k+1}}A\\[4pt] \ct{P_k}=Q+A' + T + r'\ct{P_{k+1}}(A-B K_k),\qquad \ca{u}=-K_k\,\cs{x}\end{array}',
        # G6
        'step': r'\ca{\delta u}=k+K\,\cs{\delta x},\qquad k=-Q_{uu}^{-1}Q_u,\qquad K=-Q_{uu}^{-1}Q_{ux}',
        'quu': r'Q_{uu}=L_{uu}+f_u' + T + r"\ct{V'_{xx}}f_u\;\cg{+\;\ct{V'_x}\cdot f_{uu}}",
        # G8
        'decrease': r'\ct{\ell_N}\bigl(f(\cs{x},\kappa(\cs{x}))\bigr)-\ct{\ell_N}(\cs{x})\;\le\;-\,\ell\bigl(\cs{x},\kappa(\cs{x})\bigr)\,\Delta t',
        'soft': r'\min_{\ca{u},\,\cp{s}\ge 0}\;J(\ca{u})+\cp{\rho_1 s+\rho_2 s^2}\qquad\text{so that}\qquad h(\ca{u})\le\cp{s}',
        # G9
        'offset': r'\cs{x_{k+1}}=f(\cs{x_k},\ca{u_k})+B_d\,\ck{\hat d},\qquad \ck{\hat d}\leftarrow\ck{\hat d}+L\,(\cs{x}_{\text{measured}}-\cs{x}_{\text{expected}})',
        # G10
        'contact': r'\ck{\varphi(\cs{q})}\ge 0,\qquad \ca{\lambda}\ge 0,\qquad \ck{\varphi(\cs{q})}\cdot\ca{\lambda}=0',
    },
    'C7_eq_',
)
