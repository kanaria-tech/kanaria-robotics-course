"""scenario test: a cart at 1.5 m/s, a person steps out of a door `d` metres ahead with walking speed `w`. vectorised

A contact counts at every speed of the cart above zero. A person who walks into a cart that stands is not counted;
`ver=2` has 18 more of these among the 2,500 crossings. Place and speed of a contact belong to the same moment.

The score is for the search. It is taken at one moment, when the person enters the lane, before the cart moves on:
free way minus the way that the cart needs to stop (negative = too late). If the whole cart has passed by then, the crossing is
harmless and gets a large score, 1 m plus the way past the person."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np

STANDS = 1e-9  # m/s: at this speed or below the cart stands (only against rounding errors of the computer)


def sim(d, w, ver, delay=10, dt=0.02, V=1.5, a=1.0, T=0.25, m=0.15, Y0=1.45, vis=0.85, rec=False, door=0.6, real=1.0):
    d = np.asarray(d, float)
    w = np.asarray(w, float)
    n = d.shape
    x = np.zeros(n)
    v = np.where(d < 1.5, np.sqrt(np.maximum(door**2, V * V - 2 * a * (1.5 - d))), V) if ver >= 2 else np.full(n, V)
    hit = np.zeros(n)
    score = np.full(n, np.nan)  # nan: the person has not entered the lane yet
    buf = []
    R = []
    for k in range(int(9 / dt)):
        t = k * dt
        y = np.maximum(0, Y0 - w * t)
        g = d - x
        seen = np.where((y < vis) & (g > -0.6), np.minimum(4, np.maximum(g, 0)), 4.0)
        buf.append(seen)
        s = buf[max(0, k - delay)]
        inl = y < 0.45
        hit = np.where(inl & (g <= 0) & (g > -0.15) & (v > STANDS) & (hit == 0), v, hit)  # before v and x change
        enters = inl & np.isnan(score)
        score = np.where(enters, np.where(g > -0.15, g - (v * T + v * v / (2 * a)), 1 - g), score)
        lim = np.full(n, V)
        if ver >= 1:
            lim = np.minimum(lim, a * (np.sqrt(T * T + 2 * np.maximum(0, s - m) / a) - T))
        if ver >= 2:
            lim = np.where((g < 1.5) & (g > -0.2), np.minimum(lim, door), lim)
        v = v + np.clip(lim - v, -real * dt, a * dt)
        v = np.where(hit > 0, 0, v)
        x = x + v * dt
        if rec:
            R.append((float(x), float(y), float(v)))
    return (hit, score, R) if rec else (hit, score)


if __name__ == '__main__':
    D, W = np.meshgrid(np.linspace(0.4, 5, 50), np.linspace(0.3, 2.8, 50))
    for v in (0, 1, 2):
        h, m = sim(D, W, v)
        print(
            v,
            'contacts',
            int((h > 0).sum()),
            'of 2500 = %.1f %%' % (100 * (h > 0).mean()),
            'fastest %.2f' % h.max(),
            'mean speed %.2f' % h[h > 0].mean() if (h > 0).any() else '',
        )
