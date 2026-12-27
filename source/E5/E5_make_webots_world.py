import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json, math, random
from webots_viewpoint import vp

D = ROOT + '/webots_exercises/E5_which_weed/'
TEAL = '0.04 0.54 0.56'
ORG = '0.89 0.34 0.18'
DARK = '0.13 0.19 0.24'
LIGHT = '0.93 0.94 0.95'
AMB = '0.95 0.66 0.23'


def shp(x, y, z, geo, col, rot='', ro=0.8, sh=True):
    return f'Pose {{ translation {x:g} {y:g} {z:g} {rot} children [ Shape {{ appearance PBRAppearance {{ baseColor {col} roughness {ro} metalness 0 }} geometry {geo} castShadows {"TRUE" if sh else "FALSE"} }} ] }}\n'


B = lambda x, y, z: f'Box {{ size {x:g} {y:g} {z:g} }}'
C = lambda r, h: f'Cylinder {{ radius {r:g} height {h:g} }}'


def leaf(V, F, a, L, W, h0, h1, h2, tip, n=4):
    """one leaf: strip along direction a, length L, width W, heights at start, middle, end"""
    b = len(V)
    ca, sa = math.cos(a), math.sin(a)
    for i in range(n + 1):
        t = i / n
        r = 0.06 + t * (L - 0.06)
        w = W * math.sin(math.pi * min(1, 0.12 + t * 0.88)) ** tip if i < n else 0
        z = (1 - t) * (1 - t) * h0 + 2 * t * (1 - t) * h1 + t * t * h2
        for s in (-1, 0, 1):
            V.append((r * ca - s * w * sa, r * sa + s * w * ca, max(0.012, z + (0.04 if s else -0.03) * (w > 0))))
    for i in range(n):
        for s in (0, 1):
            p = b + 3 * i + s
            q = p + 1
            u = p + 3
            v = q + 3
            F.append((p, u, v, q))


def geo(name, V, F):
    return (
        f'DEF {name} IndexedFaceSet {{ coord Coordinate {{ point [ '
        + ', '.join('%.3f %.3f %.3f' % v for v in V)
        + ' ] } coordIndex [ '
        + ', '.join('%d %d %d %d -1' % f for f in F)
        + ' ] creaseAngle 1.2 }'
    )


def lettuce(sd):
    R = random.Random(sd)
    V = []
    F = []
    for ring, (k, L, W, h) in enumerate(((8, 1.0, 0.36, (0.10, 0.34, 0.16)), (7, 0.74, 0.30, (0.12, 0.55, 0.42)), (5, 0.44, 0.22, (0.2, 0.62, 0.62)))):
        for i in range(k):
            leaf(V, F, 2 * math.pi * (i + ring * 0.5) / k + R.uniform(-0.14, 0.14), L * R.uniform(0.92, 1.0), W * R.uniform(0.9, 1.1), *h, 0.55)
    return V, F


def simple(sd):
    R = random.Random(sd)
    V = []
    F = []
    for i in range(7):
        leaf(V, F, 2 * math.pi * i / 7 + R.uniform(-0.14, 0.14), R.uniform(0.9, 1), 0.40, 0.10, 0.40, 0.18, 0.55, 3)
    for i in range(4):
        leaf(V, F, 2 * math.pi * i / 4 + 0.4, 0.6, 0.30, 0.15, 0.6, 0.5, 0.55, 2)
    return V, F


def weed(kind, sd):
    R = random.Random(sd)
    V = []
    F = []
    if kind == 0:
        for i in range(4):
            leaf(V, F, math.pi / 2 * i + 0.3, 1.0, 0.27, 0.1, 0.55, 0.30, 0.9)
        for i in range(4):
            leaf(V, F, math.pi / 2 * i + 1.08, 0.52, 0.17, 0.2, 0.65, 0.7, 0.9)
    elif kind == 1:
        for i in range(9):
            leaf(V, F, 2 * math.pi * i / 9 + R.uniform(-0.1, 0.1), R.uniform(0.8, 1), 0.13, 0.1, 0.75, 0.35, 1.0)
    else:
        for i in range(7):
            leaf(V, F, 2 * math.pi * i / 7 + R.uniform(-0.1, 0.1), R.uniform(0.85, 1), 0.34, 0.1, 0.40, 0.18, 0.6)
        for i in range(5):
            leaf(V, F, 2 * math.pi * i / 5 + 0.3, 0.5, 0.18, 0.2, 0.5, 0.5, 0.6)
    return V, F


ROWS = (-0.36, 0, 0.36)
STEP = 0.30
N = 33
X0 = 0.35


def field(seed, young=False, nw=60):
    R = random.Random(seed)
    P = []
    for y in ROWS:
        for k in range(N):
            P.append(
                dict(
                    t='L',
                    x=round(X0 + k * STEP + R.gauss(0, 0.013), 3),
                    y=round(y + R.gauss(0, 0.013), 3),
                    r=round(R.uniform(0.042, 0.066) if young else min(0.125, max(0.060, R.gauss(0.096, 0.017))), 3),
                    g=R.randrange(3),
                    a=round(R.uniform(0, 6.28), 2),
                    q=min(0.80, max(0.50, R.gauss(0.665, 0.060))),
                )
            )
    while len(P) < 3 * N + nw:
        r = min(0.135, max(0.030, math.exp(R.gauss(math.log(0.074), 0.42))))
        x, y = R.uniform(0.25, X0 + (N - 1) * STEP + 0.05), R.uniform(-0.55, 0.55)
        if all(math.hypot(x - p['x'], y - p['y']) > (p['r'] + r) * (0.86 if p['t'] == 'L' else 0.95) for p in P):
            P.append(
                dict(
                    t='W',
                    x=round(x, 3),
                    y=round(y, 3),
                    r=round(r, 3),
                    g=R.randrange(3),
                    a=round(R.uniform(0, 6.28), 2),
                    q=min(0.82, max(0.40, R.gauss(0.60, 0.080))),
                )
            )
    return P


def col(p, R):
    g = R.uniform(0.50, 0.62) if p['t'] == 'L' else R.uniform(0.44, 0.58)
    return f"{g*p['q']:.3f} {g:.3f} {g*(.36 if p['t']=='L' else .40):.3f}"


def world(name, title, P, info):
    R = random.Random(5)
    s = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture E5: which weed is a weed?"
    "{info}"
  ]
  title "{title}"
  basicTimeStep 20
  coordinateSystem "ENU"
}}
'''
    s += 'Viewpoint {\n  ' + '\n  '.join(vp([0.9, -6.0, 4.3], [4.1, 0.55, 0.0], 1.02).split(';')) + '\n}\n'
    s += '''Background { skyColor [ 0.74 0.85 0.93 ] luminosity 0.8 }
DirectionalLight { ambientIntensity 0.55 direction 0.25 0.55 -1 intensity 1.7 castShadows FALSE }
'''
    s += shp(5, 0, -0.06, B(24, 16, 0.08), '0.36 0.27 0.20') + shp(5, 0, -0.012, B(10.6, 1.30, 0.024), '0.42 0.31 0.23')
    for y in (-1.72, 1.72):
        s += shp(5, y, -0.012, B(10.6, 1.30, 0.024), '0.42 0.31 0.23')
    for x in (-3.4, 13.4):
        s += shp(x, 0, -0.018, B(5.2, 16, 0.03), '0.44 0.56 0.30')
    for i in range(70):
        s += shp(
            R.uniform(-0.2, 10.2),
            R.choice((-1, 1)) * R.uniform(0.70, 0.96),
            0.0,
            f'Sphere {{ radius {R.uniform(.010,.026):.3f} subdivision 1 }}',
            '0.33 0.25 0.18',
            sh=False,
        )
    # one group of all geometries, hidden under the ground, to USE them
    s += 'Pose { translation 0 0 -5 children [\n'
    for i in range(3):
        s += f'Shape {{ geometry {geo(f"LET{i}",*lettuce(i))} }}\nShape {{ geometry {geo(f"WEE{i}",*weed(i,i+7))} }}\nShape {{ geometry {geo(f"FAR{i}",*simple(i+3))} }}\n'
    s += '] }\n'
    # neighbour beds (scenery)
    s += 'DEF BED Group { children [\n'
    A = [
        'DEF G1 PBRAppearance { baseColor 0.38 0.57 0.21 roughness 0.8 metalness 0 }',
        'DEF G2 PBRAppearance { baseColor 0.41 0.60 0.22 roughness 0.8 metalness 0 }',
    ]
    yg = name != 'bed'
    k = 0
    for y in ROWS:
        for i in range(N):
            ap = A[k] if k < 2 else 'USE G%d' % (1 + R.randrange(2))
            k += 1
            r = R.uniform(0.045, 0.068) if yg else R.uniform(0.085, 0.12)
            s += f'Transform {{ translation {X0+i*STEP+R.gauss(0,.012):.3f} {y+R.gauss(0,.012):.3f} 0 rotation 0 0 1 {R.uniform(0,6.28):.2f} scale {r:.3f} {r:.3f} {r:.3f} children [ Shape {{ appearance {ap} geometry USE FAR{i%3} }} ] }}\n'
    s += '] }\n'
    s = (
        s.replace('DEF BED Group {', 'Pose { translation 0 1.72 0 children [ DEF BED Group {', 1).rstrip()
        + ' ] }\nPose { translation 0 -1.72 0 children [ USE BED ] }\n'
    )
    n = dict(L=0, W=0)
    for p in P:
        n[p['t']] += 1
        p['n'] = f"{p['t']}{n[p['t']]}"
        r = p['r']
        h = r * (1.0 if p['t'] == 'L' else 1.1)
        s += f"DEF {p['n']} Transform {{ translation {p['x']} {p['y']} 0 rotation 0 0 1 {p['a']} scale {r} {r} {h:.3f} children [ Shape {{ appearance DEF {p['n']}C PBRAppearance {{ baseColor {col(p,R)} roughness 0.8 metalness 0 }} geometry USE {'LET' if p['t']=='L' else 'WEE'}{p['g']} }} ] }}\n"
    # wet spots, waiting under the ground
    for i in range(260):
        s += f"DEF S{i} Transform {{ translation 0 0 -1 scale 1 1 1 children [ Shape {{ appearance {'DEF WET ' if i==0 else 'USE WET'}{'PBRAppearance { baseColor 0.22 0.45 0.78 roughness 0.3 metalness 0 }' if i==0 else ''} geometry {'DEF SPOT Box { size 1 1 0.006 }' if i==0 else 'USE SPOT'} castShadows FALSE }} ] }}\n"
    sh = False
    b = ''
    for y in (-0.86, 0.86):
        b += shp(0, y, 0.62, B(1.30, 0.08, 0.10), DARK, sh=sh)
        for x in (-0.52, 0.52):
            b += (
                shp(x, y, 0.20, C(0.20, 0.10), '0.10 0.12 0.14', 'rotation 1 0 0 1.5708', sh=sh)
                + shp(x, y, 0.20, C(0.10, 0.115), ORG, 'rotation 1 0 0 1.5708', sh=sh)
                + shp(x, y, 0.42, B(0.07, 0.05, 0.36), DARK, sh=sh)
            )
    b += shp(-0.05, 0, 1.16, B(0.96, 1.80, 0.10), TEAL, sh=sh, ro=0.5) + shp(-0.05, 0, 1.22, B(0.86, 1.56, 0.02), '0.10 0.16 0.30', sh=sh, ro=0.25)
    for y in (-0.52, 0, 0.52):
        b += shp(-0.05, y, 1.232, B(0.86, 0.012, 0.006), '0.75 0.80 0.84', sh=sh)
    for x in (-0.45, 0.35):
        for y in (-0.86, 0.86):
            b += shp(x, y, 0.90, B(0.06, 0.06, 0.50), DARK, sh=sh)
    b += shp(0.45, 0, 1.13, B(0.10, 0.16, 0.12), AMB, sh=sh)
    b += (
        shp(-0.45, 0, 0.36, B(0.05, 1.24, 0.04), DARK, sh=sh)
        + ''.join(shp(-0.45, -0.55 + 0.1 * i, 0.32, C(0.012, 0.06), ORG, sh=sh) for i in range(12))
        + ''.join(shp(-0.45, y, 0.74, B(0.04, 0.04, 0.76), DARK, sh=sh) for y in (-0.45, 0.45))
    )
    b += shp(-0.30, 0, 1.33, C(0.13, 0.20), LIGHT, '', sh=sh)
    s += f'''DEF ROBOT Robot {{
  children [
    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [
        LinearMotor {{ name "drive" maxVelocity 5 maxForce 5000 }}
        PositionSensor {{ name "position" }}
      ]
      endPoint Solid {{
        translation -1.2 0 0
        children [
          {b}          Camera {{
            translation 0.45 0 1.06
            rotation 0 1 0 1.570796
            name "camera"
            fieldOfView 1.085
            width 160
            height 120
            near 0.05
            noise 0.015
          }}
        ]
        name "carrier"
        physics Physics {{ density -1 mass 60 centerOfMass [ 0 0 0.6 ] inertiaMatrix [ 5 5 5 0 0 0 ] }}
      }}
    }}
    Display {{ name "board" width 760 height 372 }}
  ]
  name "weeding robot"
  controller "weeder"
  supervisor TRUE
}}
'''
    open(D + f'worlds/{name}.wbt', 'w').write(s)
    json.dump([{k: p[k] for k in ('n', 'x', 'y', 'r')} for p in P], open(D + f'controllers/weeder/{name}.json', 'w'))


if __name__ == '__main__':
    world('bed', 'E5 - Which weed?', field(2026), 'A robot drives over a bed of lettuce. It has a camera in front and a bar with nozzles at the back.')
    world(
        'young_bed',
        'E5 - Which weed? Young lettuce',
        field(77, True),
        'The same robot, but the lettuce was planted two weeks later. The network has never seen such small ones.',
    )
