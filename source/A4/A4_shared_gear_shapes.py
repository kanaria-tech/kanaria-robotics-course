import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

COP = (0.80, 0.47, 0.22)
CU_D = (0.93, 0.60, 0.32)
STEEL = (0.62, 0.68, 0.73)
STL2 = (0.47, 0.54, 0.60)


def inv_gear(Z, m=1.0, pa=20.0, add=1.0, ded=1.2, bl=0.0, n=7):
    """external involute gear, one tooth centred on angle 0. returns Nx2 (y up)"""
    pa = math.radians(pa)
    rp = m * Z / 2
    rb = rp * c_(pa)
    ra = rp + add * m
    rr = max(rp - ded * m, 0.2 * m)
    inv = math.tan(pa) - pa
    half = pi / (2 * Z) - bl / (2 * rp)
    r0 = max(rb, rr)
    R = np.linspace(r0, ra, n)
    al = np.arccos(np.clip(rb / R, -1, 1))
    th = half + inv - (np.tan(al) - al)
    th = np.maximum(th, 0.02 / Z)
    P = []
    for i in range(Z):
        c0 = 2 * pi * i / Z
        P.append((rr, c0 - pi / Z * 0.98))
        P.append((rr, c0 - th[0])) if rr < r0 else None
        P += [(R[j], c0 - th[j]) for j in range(n)]
        P += [(R[j], c0 + th[j]) for j in range(n - 1, -1, -1)]
        P.append((rr, c0 + th[0])) if rr < r0 else None
    P = np.array(P)
    return np.stack([P[:, 0] * np.cos(P[:, 1]), P[:, 0] * np.sin(P[:, 1])], 1)


def int_gear(Z, m=1.0, pa=20.0, add=0.9, ded=1.2, n=7):
    """hole of an internal gear: the shape of an external gear with swapped heights; a GAP is centred on angle 0"""
    return inv_gear(Z, m, pa, ded, add, 0, n)


def rotp(P, a):
    c, s = c_(a), s_(a)
    return P @ np.array([[c, s], [-s, c]])


def dr(c, P, o, sc, fill, stroke=None, lw=2, a=1.0):
    k = c.c
    q = [(o[0] + p[0] * sc, o[1] - p[1] * sc) for p in P]
    k.new_path()
    k.move_to(*q[0])
    [k.line_to(*p) for p in q[1:]]
    k.close_path()
    c.col(fill, a)
    (k.fill_preserve if stroke else k.fill)()
    (c.col(stroke), k.set_line_width(lw), k.stroke()) if stroke else None


def ring(c, P, o, sc, Ro, fill, bg):
    c.circ(*o, Ro * sc, fill=fill)
    dr(c, P, o, sc, bg)


def planet_phase(phi, ths, Zs, Zp):
    return phi + pi + (Zs * (phi - ths) - pi) / Zp


def ring_phase(phi, thp, Zp, Zr):
    return phi - (Zp * (phi - thp)) / Zr  # int_gear has a gap at 0: gap meets planet tooth


class Planet:
    def __init__(s, Zs=18, Zp=18, n=3):
        s.Zs, s.Zp, s.Zr, s.n = Zs, Zp, Zs + 2 * Zp, n
        s.S = inv_gear(Zs, bl=0.05)
        s.P = inv_gear(Zp, bl=0.05)
        s.R = int_gear(s.Zr)
        s.i = 1 + s.Zr / Zs
        s.a = (Zs + Zp) / 2

    def draw(s, c, o, sc, th, bg, cs=ACT, cp=AMB, cr=INK, carrier=SENSE, mark=WHITE, arm=True):
        ca = th / s.i
        ring(c, rotp(s.R, ring_phase(0, planet_phase(0, 0, s.Zs, s.Zp), s.Zp, s.Zr)), o, sc, s.Zr / 2 + 3.2, cr, bg)
        pc = [(s.a * c_(ca + 2 * pi * j / s.n), s.a * s_(ca + 2 * pi * j / s.n)) for j in range(s.n)]
        if arm:
            q = [(o[0] + p[0] * sc, o[1] - p[1] * sc) for p in pc]
            c.line(q + [q[0]], carrier, sc * 3.4, 1)
        for j, p in enumerate(pc):
            f = ca + 2 * pi * j / s.n
            oo = (o[0] + p[0] * sc, o[1] - p[1] * sc)
            dr(c, rotp(s.P, planet_phase(f, th, s.Zs, s.Zp)), oo, sc, cp)
            c.circ(*oo, sc * 2.6, fill=carrier)
        dr(c, rotp(s.S, th), o, sc, cs)
        c.circ(*o, sc * 2.4, fill=mark)
        m = (o[0] + sc * 6.2 * c_(th), o[1] - sc * 6.2 * s_(th))
        c.circ(*m, sc * 1.3, fill=mark)


def flex(phi, Nf=60, Nc=62, r0=29.6, d=1.0, h=1.15):
    """strain wave: outline of the flexspline for wave generator angle phi, and the circular spline hole"""
    rot_ = -phi * (Nc - Nf) / Nf
    P = []
    for i in range(Nf):
        for f, hh in ((-0.5, 0), (-0.27, 0), (-0.12, h), (0.12, h), (0.27, 0)):
            ps = 2 * pi * (i + f) / Nf + rot_
            w = 2 * (ps - phi)
            th = ps - d / (2 * r0) * math.sin(w) * 1.0
            r = r0 + d * math.cos(w) + hh * 0.9
            P.append((r * c_(th), r * s_(th)))
    C = []
    for i in range(Nc):
        for f, hh in ((-0.5, 0), (-0.27, 0), (-0.12, h), (0.12, h), (0.27, 0)):
            th = 2 * pi * (i + f) / Nc
            r = r0 + d + hh + 0.12
            C.append((r * c_(th), r * s_(th)))
    return np.array(P), np.array(C), rot_


def cyclo(N=12, R=30.0, Rr=2.6, E=1.35, n=1400):
    """disc of a cycloidal drive with N ring pins, N-1 lobes"""
    f = np.linspace(0, 2 * pi, n, endpoint=False)
    psi = np.arctan2(np.sin((1 - N) * f), R / (E * N) - np.cos((1 - N) * f))
    x = R * np.cos(f) - Rr * np.cos(f + psi) - E * np.cos(N * f)
    y = -R * np.sin(f) + Rr * np.sin(f + psi) + E * np.sin(N * f)
    return np.stack([x, y], 1)
