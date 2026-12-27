"""run weeder.py with the stand-in camera; fast.run(world='bed', SPEED=.5, ...) -> (text, Bed)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re, io, contextlib, os

W = ROOT + '/webots_exercises/E5_which_weed/'
sys.path[:0] = [(ROOT + '/E5/E5_fake_webots'), W + 'controllers/weeder']
sys.dont_write_bytecode = True
import controller as K, tools

_of = tools.Bed.find_plants


def fp(s):
    o = _of(s)
    for q in o:
        q['size'] = 1.0853 * q['size'] + 0.357
        q['colour'] = 0.8542 * q['colour'] + 0.1138
    return o


tools.Bed.find_plants = fp
_pc = {}
_p = K.picture


def pc(P, cx, **k):
    key = (id(P), round(cx, 4))
    if key not in _pc:
        _pc[key] = _p(P, cx, **k)
    return _pc[key]


K.picture = pc


def run(world='bed', decide=None, **c):
    K.WORLD = world if '/' in world else W + f'worlds/{world}.wbt'
    s = open(W + 'controllers/weeder/weeder.py').read()
    for k, v in c.items():
        s, n = re.subn(rf'(?m)^{k} = \S+', f'{k} = {v!r}', s)
        assert n == 1, k
    if decide:
        s = s.replace('return plant.p > CUT', decide)
    g = {}
    f = io.StringIO()
    with contextlib.redirect_stdout(f):
        exec(compile(s, 'weeder', 'exec'), g)
    return f.getvalue(), g['bed']


def cost(b):
    m = sum(1 for t in b.truth if t['n'][0] == 'W' and not t.get('dead'))
    k = sum(1 for t in b.truth if t['n'][0] == 'L' and t.get('dead'))
    return b.miss * m + b.kill * k + 0.1 * b.ml + b.time, m, k
