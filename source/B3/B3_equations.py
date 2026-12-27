"""Formulas of lecture B3 as pictures.   .venv/bin/python B3/B3_equations.py"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B3']
import start  # goes to the main folder
from eq import render

render({
    # main part
    'cone': r'\ca{F_{\text{side}}}\le\mu\,\cs{N}',
    'lag': r'\ca{\ell}=\frac{\mu\,\cs{N}}{\ct{k}}',
    'touch': r'\ca{F}=v\,\sqrt{m\,\ct{k}}',
    'drawer': r'\ca{L}<2\,\mu\,a',
    'depth': r'\ca{d}\approx\frac{\cs{\text{play}}}{\tan\theta}',
    # Go deeper
    'comp': r'\cs{g}\ge 0,\qquad \ca{N}\ge 0,\qquad \cs{g}\,\ca{N}=0',
    'slide': r'|\ca{F_t}|\le\mu N,\qquad \cs{s}=|v_t|,\qquad \cs{s}\,(\mu N-|\ca{F_t}|)=0',
    'jump': r'\ca{\Delta x}=\frac{2\,(\mu_s-\mu_k)\,m\,g}{K}+v\,T,\qquad T\approx\pi\sqrt{\frac{m}{K}}',
    'circle': r'\ca{r_{\text{tip}}}=\sqrt{r^2-\ct{\ell}^2}',
    'ellipse': r'\left(\frac{\ca{F}}{\mu N}\right)^{2}+\left(\frac{\ct{M}}{\bar r\,\mu N}\right)^{2}\le 1',
    'turn': r'\frac{\ca{\omega}}{v}=\frac{x}{\bar r^{2}+x^{2}+y^{2}}',
    'stick': r'\frac{\cs{A_{\text{stick}}}}{A}=\left(1-\frac{\ca{F_t}}{\mu N}\right)^{2/3}',
    'alarm': r'\ca{T}=\frac{1}{f\,p^{\,n}}',
    'two': r'\ca{d}=\frac{(R-x)\cos\theta-r}{\sin\theta}',
    'twox': r'x=-R+\rho+(r-\rho)\cos\theta-\rho\sin\theta',
    'jam': r'\frac{\ct{M}}{r\,F_z}=\pm\lambda-\mu\,(1+\lambda)\,\frac{\ca{F_x}}{F_z},\qquad \lambda=\frac{l}{2\,r\,\mu}',
    'wedge': r'\ca{\theta}>\frac{c}{\mu},\qquad c=\frac{D-d}{D}',
    'centre': r'\frac{1}{\ca{k_{\text{tip}}}}=\frac{1}{\ct{k}}+\frac{h^{2}}{\cs{\kappa}}',
    'capture': r'\ca{e_{\max}}=c+\rho\,(1-\sin\beta),\qquad \tan\beta=\mu',
    'mean': r'\ca{T}=\frac{2\pi\,\cs{\sigma}^{2}}{\ct{d}\,v}',
    'sink': r'\ca{z}\approx\frac{1}{2}\,\frac{F}{m}\,t^{2},\qquad t=\frac{w}{v}',
    'sinkb': r'\ca{z}=\frac{F}{b}\left[\,t-\frac{m}{b}\left(1-e^{-b\,t/m}\right)\right]',
    'belief': r'\ct{P_n}=\frac{p\,q^{\,n}}{p\,q^{\,n}+(1-p)}',
    'error': r'\ca{e}=\frac{F_s}{\ct{k}}+v\,t_d',
}, 'B3_eq_')
