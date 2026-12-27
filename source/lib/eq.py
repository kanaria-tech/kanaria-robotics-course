"""LaTeX equations -> transparent PNG + size table.  render({'name': tex})"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import subprocess, os, json, hashlib, sys, tempfile, fcntl
from PIL import Image

OUT = ROOT + '/equations/'
os.makedirs(OUT, exist_ok=True)
PRE = r'''\documentclass[10pt,border=1pt]{standalone}
\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb,bm,xcolor}
\definecolor{ink}{HTML}{17212B}\definecolor{s}{HTML}{0B8A8F}\definecolor{t}{HTML}{5B51B8}\definecolor{a}{HTML}{E4572E}\definecolor{p}{HTML}{B9770E}\definecolor{g}{HTML}{5F6E7B}\definecolor{k}{HTML}{2E9E5B}\definecolor{xr}{HTML}{D93B2B}\definecolor{yg}{HTML}{2E9E5B}\definecolor{zb}{HTML}{2E70DB}\definecolor{w}{HTML}{FFFFFF}
\newcommand{\cs}[1]{{\color{s}#1}}\newcommand{\ct}[1]{{\color{t}#1}}\newcommand{\ca}[1]{{\color{a}#1}}\newcommand{\cg}[1]{{\color{g}#1}}\newcommand{\ck}[1]{{\color{k}#1}}\newcommand{\cp}[1]{{\color{p}#1}}
\newcommand{\cx}[1]{{\color{xr}#1}}\newcommand{\cy}[1]{{\color{yg}#1}}\newcommand{\cz}[1]{{\color{zb}#1}}
\newcommand{\T}[2]{{}^{#1}T_{#2}}\renewcommand{\arraystretch}{1.12}
\begin{document}\color{ink}$\displaystyle '''


def render(eqs, prefix):
    """safe for several modules at once: own temp folder, size table under a lock. Use a prefix that is unique for the deck, e.g. 'B1_part1_eq_'"""
    f = OUT + 'sizes.json'
    J = json.load(open(f)) if os.path.exists(f) else {}
    new, failed = {}, []
    with tempfile.TemporaryDirectory(prefix='eq_') as d:
        for n, tex in eqs.items():
            k = prefix + n
            h = hashlib.md5((PRE + tex).encode()).hexdigest()
            if J.get(k, {}).get('h') == h and os.path.exists(OUT + k + '.png'):
                continue
            open(d + '/e.tex', 'w').write(PRE + tex + r'$\end{document}')
            r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'e.tex'], cwd=d, capture_output=True, text=True)
            if r.returncode:
                print('FAIL', k, r.stdout[-600:])
                failed.append(k)
                continue
            subprocess.run(['pdftocairo', '-png', '-transp', '-r', '900', '-singlefile', 'e.pdf', OUT + k], cwd=d, check=True)
            w, hh = Image.open(OUT + k + '.png').size
            new[k] = dict(h=h, w=w / 900, ht=hh / 900, tex=tex)
    with open(OUT + '.lock', 'w') as L:
        fcntl.flock(L, fcntl.LOCK_EX)
        J = json.load(open(f)) if os.path.exists(f) else {}
        J.update(new)
        t = f + '.new'
        json.dump(J, open(t, 'w'), indent=0)
        os.replace(t, f)
    print(len(new), 'new,', len(J), 'equations')
    if failed:
        sys.exit('NOT DRAWN, the old pictures are still there: ' + ', '.join(failed) + '\nIf standalone.cls is missing, another TeX was found: see docs/HOWTO.md')
