"""Curves of the native charts of the deck and the book, written to A6_slide_data.json. The numbers behind them are printed.

    .venv/bin/python A6/A6_slide_data.py"""

import json
import math

import numpy as np
from A6_model import *
from A6_numbers import L, NAMES, head, loop, margins

D = {}
r2 = lambda y: [round(float(v), 2) for v in np.asarray(y)]
at = lambda o, t: np.rint(np.asarray(t) / DT).astype(int)

if __name__ == '__main__':
    # A6.1 the load moves the resting place, the sum moves it back
    t = np.arange(0, 4.0, 0.04)
    D['sum_t'] = r2(t)
    D['sum'] = [r2(run(load=1.0, ki=ki, delay=0.02, push=0)['q'][at(0, t), 0]) for ki in (0.0, 40.0)]
    # A6.2 three dampings
    t = np.arange(0, 2.5, 0.02)
    D['damp_t'] = r2(t)
    D['damp'] = [r2(run(load=1.0, kd=kd, ki=0.0, knows=1.0, push=0.0, start=20.0, load_at=0.0, T=3.0, motor=99)['q'][at(0, t), 0]) for kd in (0.5, 3.0, 15.0)]
    # A6.2 three loads after the push, and the sum with too much weight (1 kg, 20 ms)
    t = np.arange(-0.2, 1.8, 0.02)
    D['push_t'] = r2(t)
    o = run(load=L, delay=0.02)
    D['push'] = [r2(o['q'][at(0, t + 4), i]) for i in range(3)]
    t = np.arange(-0.2, 4.0, 0.04)
    D['ki_t'] = r2(t)
    D['ki'] = [r2(run(load=1.0, ki=ki, delay=0.02, T=8.5)['q'][at(0, t + 4), 0]) for ki in (40.0, 200.0)]
    # A6.3 energy in one swing of the empty hand at its own rhythm: what the late P (and the sum) put in, what D and friction take out
    w = margins(0.0, 1.0, 0.0)['wc']
    ms = np.arange(0, 81, 4)
    x = w * (ms / 1000 + 0.002)
    put = math.pi * KP * np.sin(x) + math.pi * KI / w * np.cos(x)
    out = math.pi * KD * w * np.cos(x) + math.pi * FRICTION * w
    D['en_ms'], D['en_in'], D['en_out'] = ms.tolist(), r2(put), r2(out)
    fine = np.arange(0, 80, 0.1)
    xf = w * (fine / 1000 + 0.002)
    d = KP * np.sin(xf) + KI / w * np.cos(xf) - KD * w * np.cos(xf) - FRICTION * w
    print(f'swing {w / 2 / math.pi:.2f} per s; puts in more than it takes out from {fine[np.argmax(d > 0)]:.1f} ms on')
    # A6.3 let go: the empty hand with data 60 ms old, from 6 s on 0.4 times the strength
    o = run(load=0.0, delay=0.06, later=(6.0, 0.4), T=8.0)
    t = np.arange(3.8, 7.8, 0.02)
    D['let_t'], D['let'] = r2(t - 4), r2(o['q'][at(0, t), 0])
    q = np.abs(o['q'][:, 0])
    print('let go: swing before', np.ptp(o['q'][at(0, 5.0) : at(0, 6.0), 0]).round(1), 'deg; within 1 deg after', round((np.where(q > 1)[0][-1] + 1) * DT - 6.0, 2), 's; without the change', np.ptp(run(load=0.0, delay=0.06)['q'][-500:, 0]).round(1))
    # A6.4 noise and prediction, bars
    D['noise'] = []
    for s, f in ((1.0, 0.0), (3.0, 0.0), (1.0, 0.005)):
        o = run(load=0.5, strength=s, noise=0.05, tau_filter=f, push=0, delay=0.02, load_at=0.0, T=8.0)
        D['noise'].append(round(float(o['u'][1500:, 0].std()), 2))
        print(f'   the hand itself, strength {s}, filter {f}: standard deviation {o["q"][1500:, 0].std():.3f} deg, from lowest to highest {np.ptp(o["q"][1500:, 0]):.2f} deg')
    print('noise 0.05 deg, 0.5 kg: torque, standard deviation', D['noise'], 'for strength 1, 3, and 1 with a filter of 5 ms')
    D['known'] = [round(float(facts(run(load=1.0, knows=k, delay=0.02))['dip_load'][0]), 1) for k in (0.0, 0.8, 1.0)]
    print('known load', D['known'])
    # A6.5 first push that is lost, for the motor, at 45 degrees with 1 kg
    D['motor'] = [6.5, 7.0, 7.5, 8.0, 8.5]
    D['lost'] = []
    for m in D['motor']:
        p = np.arange(0, 40.1, 0.5)
        ok = facts(run(load=1.0, target=45.0, motor=m, delay=0.02, push=p, T=10.0))['works']
        D['lost'].append(float(p[np.argmin(ok)]) if not ok.all() else 40.5)
        ok8 = facts(run(load=1.0, target=45.0, motor=m, delay=0.02, push=p, T=8.0))['works']
        print(f'   motor {m} Nm: not calm in time in the test of 8 s, but in 10 s: pushes', p[ok & ~ok8])
    print('first push that is lost', dict(zip(D['motor'], D['lost'])))
    # A6.6 the push test over the years: older and older data
    D['age'] = [20, 24, 28, 32, 36, 40, 44, 48]  # the program works in steps of 2 ms
    D['age_past'] = [[round(float(v), 1) for v in facts(run(load=L, delay=a / 1000))['highest']] for a in D['age']]
    D['age_back'] = [[round(float(v), 2) for v in facts(run(load=L, delay=a / 1000))['back']] for a in D['age']]
    D['age_dip'] = [[round(float(v), 1) for v in facts(run(load=L, delay=a / 1000))['dip_push']] for a in D['age']]
    for a, p, b, c in zip(D['age'], D['age_past'], D['age_back'], D['age_dip']):
        print(a, 'ms: past', p, 'within 2 deg after', b, 'dip', c)
    # A6.G3 ln|S| on a linear axis, 0.5 kg
    f = np.arange(0.05, 25, 0.1)
    D['S_f'] = r2(f)
    D['S_ln'] = [r2(np.maximum(np.log(1 / np.abs(1 + loop(2 * math.pi * f, 0.5, s, 0.02))), -4)) for s in (1.0, 3.0)]
    w = np.geomspace(1e-3, 1e5, 400001)
    for s in (1.0, 3.0):
        y = -np.log(np.abs(1 + loop(w, 0.5, s, 0.02)))
        print(f'0.5 kg, strength {s}: areas up to 10^5 rad/s: above {np.trapezoid(np.maximum(y, 0), w):.1f}, below {np.trapezoid(np.maximum(-y, 0), w):.1f} (both grow with the upper end, their difference goes to zero)')
    # A6.G7 how wrong may the model be? small gain: the relative error times |T| stays below 1
    f = np.geomspace(0.5, 40, 120)
    D['T_f'] = [round(float(v), 3) for v in f]
    D['T_allow'] = []
    for s in (1.0, 3.0):
        l = loop(2 * math.pi * f, 0.5, s, 0.02)
        T = np.abs(l / (1 + l))
        D['T_allow'].append(r2(np.minimum(1 / T, 20)))
        for q in (2, 5, 10, 20):
            print(f'0.5 kg, strength {s}, {q} Hz: |T| = {np.interp(q, f, T):.2f}, allowed relative error {1 / np.interp(q, f, T):.2f}', end='; ')
        print('largest |T|', T.max().round(2))
    json.dump(D, open('A6/A6_slide_data.json', 'w'))
