import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math, random
from webots_viewpoint import vp

random.seed(4)


def ap(c, r=0.8, t=0, e=None):
    return f'PBRAppearance {{ baseColor {c} roughness {r} metalness 0 transparency {t}' + (f' emissiveColor {e}' if e else '') + ' }'


def shp(c, geo, r=0.8, t=0, e=None):
    return f'Shape {{ appearance {ap(c,r,t,e)} geometry {geo} }}'


def box(x, y, z, sx, sy, sz, c, **k):
    return f'Pose {{ translation {x:.3f} {y:.3f} {z:.3f} children [ {shp(c,f"Box {{ size {sx:.3f} {sy:.3f} {sz:.3f} }}",**k)} ] }}\n'


def cap(x, y, z, r, h, c, rot=None):
    return (
        f'Pose {{ translation {x:.3f} {y:.3f} {z:.3f} '
        + (f'rotation {rot} ' if rot else '')
        + f'children [ {shp(c,f"Capsule {{ radius {r} height {h} }}")} ] }}\n'
    )


def sph(x, y, z, r, c):
    return f'Pose {{ translation {x:.3f} {y:.3f} {z:.3f} children [ {shp(c,f"Sphere {{ radius {r} subdivision 3 }}")} ] }}\n'


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture E2: who goes first?"
    "A cart with books meets five people in a library corridor."
  ]
  title "E2 - After you"
  basicTimeStep 32
  coordinateSystem "ENU"
}
'''
v = vp([-4.4, -2.3, 3.3], [3.2, 0.12, 0.55], 0.95).split(';')
s += 'DEF VIEW Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.4 castShadows FALSE }
'''
s += box(14, 0, -0.012, 33, 4.6, 0.02, '0.60 0.64 0.67', r=0.95)
s += box(14, 0, -0.001, 33, 3.4, 0.004, '0.80 0.75 0.66', r=0.95)
W = '0.93 0.94 0.95'
WD = '0.62 0.44 0.28'
BC = ['0.04 0.54 0.56', '0.36 0.32 0.72', '0.89 0.34 0.18', '0.95 0.66 0.23', '0.18 0.62 0.36', '0.13 0.19 0.24', '0.90 0.91 0.92', '0.75 0.30 0.35']
BAG = {}


def bbox(x, y, z, sx, sy, sz, c):  # many boxes of one colour become one shape: the world stays fast
    BAG.setdefault(c, []).append((x, y, z, sx / 2, sy / 2, sz / 2))
    return ''


def flush():
    o = ''
    for c, L in BAG.items():
        P = []
        F = []
        for x, y, z, a, b, h in L:
            n = len(P)
            P += [f'{x+i*a:.3f} {y+j*b:.3f} {z+k*h:.3f}' for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
            for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
                F.append(' '.join(str(n + q) for q in f) + ' -1')
        o += (
            f'Shape {{ appearance {ap(c)} geometry IndexedFaceSet {{ coord Coordinate {{ point [ '
            + ', '.join(P)
            + ' ] } coordIndex [ '
            + ' '.join(F)
            + ' ] creaseAngle 0 } }\n'
        )
    BAG.clear()
    return o


# low shelves on both sides, 2 m units; tall wall behind the far side
def shelf(x, side, h):
    o = ''
    y = side * (1.7 + 0.17)
    n = int(round(h / 0.34))
    o += bbox(x, y, h / 2, 1.96, 0.32, h, WD)
    for r in range(n):
        o += bbox(x, y - side * 0.155, 0.05 + r * 0.34 + 0.15, 1.84, 0.03, 0.27, '0.33 0.24 0.17')
        px = x - 0.88
        while px < x + 0.80:
            w = random.uniform(0.10, 0.30)
            hh = random.uniform(0.17, 0.25)
            if random.random() < 0.86:
                o += bbox(px + w / 2, y - side * 0.175, 0.05 + r * 0.34 + 0.02 + hh / 2, w - 0.012, 0.05, hh, random.choice(BC))
            px += w
    return o


for i in range(16):
    shelf(-1 + 2 * i, 1, 1.38)
    shelf(-1 + 2 * i, -1, 0.70)
s += flush()
SK = ['0.90 0.72 0.58', '0.80 0.60 0.45', '0.93 0.77 0.64', '0.72 0.52 0.38', '0.88 0.70 0.55']
HA = ['0.20 0.13 0.09', '0.10 0.08 0.08', '0.45 0.28 0.14', '0.12 0.10 0.10', '0.55 0.55 0.57']
SH = ['0.36 0.32 0.72', '0.18 0.62 0.36', '0.95 0.66 0.23', '0.75 0.30 0.35', '0.20 0.45 0.75']
TR = ['0.16 0.20 0.28', '0.25 0.27 0.32', '0.18 0.24 0.40', '0.20 0.20 0.24', '0.35 0.30 0.27']


def person(k, x, y, th, pose):
    sk, ha, sh, tr = SK[k], HA[k], SH[k], TR[k]
    leg = (
        lambda n, yy: f'DEF P{k}_LEG_{n} Pose {{ translation 0 {yy} 0.86 rotation 0 1 0 0 children [ {cap(0,0,-.40,.075,.66,tr)} Pose {{ translation 0.05 0 -0.82 children [ {shp("0.12 0.13 0.15","Box { size 0.25 0.10 0.08 }")} ] }} ] }}\n'
    )
    ang = {'walk': (0, 0), 'read': (-1.0, -1.0), 'talk': (-0.9, 0), 'talk2': (0, -1.1)}[pose]
    arm = (
        lambda n, yy, a: f'DEF P{k}_ARM_{n} Pose {{ translation 0 {yy} 1.38 rotation 0 1 0 {a} children [ {cap(0,0,-.27,.05,.42,sh)} {sph(0,0,-.55,.055,sk)} ] }}\n'
    )
    o = f'DEF P{k} Pose {{\n translation {x} {y} 0 rotation 0 0 1 {th}\n children [\n'
    o += (
        leg('A', 0.10)
        + leg('B', -0.10)
        + cap(0, 0, 1.14, 0.165, 0.34, sh)
        + arm('A', 0.225, ang[0])
        + arm('B', -0.225, ang[1])
        + cap(0, 0, 1.50, 0.055, 0.10, sk)
        + sph(0.01, 0, 1.65, 0.115, sk)
        + sph(-0.025, 0, 1.69, 0.118, ha)
    )
    if pose == 'read':
        o += box(0.45, 0, 1.10, 0.03, 0.34, 0.24, '0.89 0.34 0.18') + box(0.435, 0, 1.10, 0.02, 0.31, 0.21, '0.97 0.96 0.92')
    if k in (0, 4):
        o += box(-0.22, 0, 1.20, 0.16, 0.28, 0.40, '0.89 0.34 0.18' if k == 0 else '0.13 0.19 0.24')
    o += f'Pose {{ translation 0 0 0.002 children [ {shp("0.15 0.14 0.12","Cylinder { radius 0.27 height 0.001 subdivision 32 }",t=.72)} ] }}\n'
    o += f'DEF P{k}_RING Pose {{ translation 0 0 -1 children [ {shp("0.95 0.66 0.23","Cylinder { radius 0.85 height 0.002 subdivision 48 }",t=.45,e="0.5 0.3 0.05")} ] }}\n ]\n}}\n'
    return o


P = [(13, 0, 3.1416, 'walk'), (11, 1.15, 1.5708, 'read'), (18.5, 0.25, -1.5708, 'talk'), (18.5, -1.15, 1.5708, 'talk2'), (22, -0.35, 0, 'walk')]
for k, p in enumerate(P):
    s += person(k, *p)
for i in range(8):
    s += f'DEF DOT{i} Pose {{ translation 0 0 -1 children [ {shp("0.89 0.34 0.18","Cylinder { radius 0.05 height 0.002 }",e="0.6 0.2 0.05")} ] }}\n'
s += box(28.0, 0, 0.002, 0.10, 3.4, 0.004, '0.18 0.62 0.36')
DK = '0.13 0.19 0.24'
WH = '0.95 0.95 0.94'
s += f'''DEF CART Robot {{
  translation 0 0 0
  children [
    Pose {{ translation 0 0 0.002 children [ {shp("0.15 0.14 0.12","Box { size 0.60 0.52 0.001 }",t=.72)} ] }}
    {box(0,0,.17,.50,.42,.16,DK)}
    {box(0,0,.29,.50,.42,.08,WH)}
    {box(-.02,.195,.62,.44,.02,.62,WH)}{box(-.02,-.195,.62,.44,.02,.62,WH)}
    {box(-.02,0,.60,.44,.37,.02,WH)}{box(-.02,0,.93,.46,.41,.03,WH)}
'''
random.seed(9)
for z in (0.33, 0.61):
    for sd in (1, -1):
        px = -0.22
        while px < 0.15:
            w = random.uniform(0.03, 0.06)
            h = random.uniform(0.16, 0.24)
            s += '    ' + box(px + w / 2, sd * 0.115, z + h / 2, w - 0.005, 0.12, h, random.choice(BC[:5]))
            px += w
s += f'''    {box(.17,0,1.02,.035,.05,.18,DK)}
    Pose {{ translation 0.19 0 1.16 rotation 0 1 0 -0.15 children [ {shp(DK,"Box { size 0.05 0.30 0.20 }")} Pose {{ translation 0.027 0.065 0.01 children [ {shp("0.4 0.95 0.95","Sphere { radius 0.028 }",e="0.2 0.9 0.9")} ] }} Pose {{ translation 0.027 -0.065 0.01 children [ {shp("0.4 0.95 0.95","Sphere { radius 0.028 }",e="0.2 0.9 0.9")} ] }} ] }}
    Pose {{ translation 0 0.20 0.07 rotation 1 0 0 1.5708 children [ {shp("0.10 0.12 0.15","Cylinder { radius 0.07 height 0.04 }")} ] }}
    Pose {{ translation 0 -0.20 0.07 rotation 1 0 0 1.5708 children [ {shp("0.10 0.12 0.15","Cylinder { radius 0.07 height 0.04 }")} ] }}
    Display {{ name "map" width 500 height 96 }}
  ]
  name "library cart"
  controller "library_cart"
  supervisor TRUE
  window "course_panel"
}}
'''
open((ROOT + '/webots_exercises/E2_after_you/worlds/after_you.wbt'), 'w').write(s)
