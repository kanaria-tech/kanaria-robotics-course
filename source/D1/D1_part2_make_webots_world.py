import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math
from webots_viewpoint import vp

B = ROOT + '/webots_exercises/D1_2_hold_it'
sys.path.insert(0, B + '/controllers/hold')
from tools import THINGS, CENTRES, inside
import numpy as np

ap = lambda c, r=0.8, m=0, n='': f'appearance {n}PBRAppearance {{ baseColor {c} roughness {r} metalness {m} }}'
bx = lambda c, a, b, d, **k: f'Shape {{ {ap(c,**k)} geometry Box {{ size {a} {b} {d} }} }}'
cy = lambda c, r, h, **k: f'Shape {{ {ap(c,**k)} geometry Cylinder {{ radius {r} height {h} subdivision 48 }} }}'
P = lambda x, y, z, ch, rot='': f'Pose {{ translation {x} {y} {z} {rot} children [ {ch} ] }}'
RZ = lambda a: f'rotation 0 0 1 {a:.6f}'
H = 0.04
TOP = 0.20
# boxes (mm): cx,cy,w,h,angle, colour, weight share
W = 39 / math.sin(math.atan2(39, 120))
a = math.atan2(39, 120)


def side(p, q, t0, t1, w):  # box along the edge p->q (counter-clockwise), inside, from t0 to t1 mm
    p, q = np.array(p, float), np.array(q, float)
    L = np.linalg.norm(q - p)
    u = (q - p) / L
    n = np.array([-u[1], u[0]])
    t1 = L - t1
    c = p + u * (t0 + t1) / 2 + n * w / 2
    return (c[0], c[1], t1 - t0, w, math.atan2(u[1], u[0]))


S = THINGS[4][3]
cake = '0.95 0.74 0.45'
BOX = {
    'BOOK': [(0, 0, 130, 60, 0, '0.36 0.32 0.72', 1)],
    'HAMMER': [(-24, 0, 172, 24, 0, '0.75 0.55 0.32', 0.12), (80, 0, 36, 90, 0, '0.45 0.50 0.56', 0.58)],
    'ANGLE': [(15, -20, 100, 30, 0, '0.55 0.60 0.66', 0.5), (-20, 15, 30, 100, 0, '0.55 0.60 0.66', 0.5)],
    'SLICE': [side(S[0], S[1], 26, 4, 12) + (cake, 1), side(S[1], S[2], 4, 4, 12) + ('0.85 0.45 0.40', 1), side(S[2], S[0], 4, 26, 12) + (cake, 1),
              side(S[0], S[1], 12, 98, 8) + (cake, 1), side(S[2], S[0], 98, 12, 8) + (cake, 1)],      # the last two: near the tip, where the cake is narrow
    'NUT': [(0, 0, 38.1, 66, k * math.pi / 3, '0.89 0.34 0.18', 1) for k in range(3)],
}


def mid(n):  # numeric centre of mass and inertia (unit mass), for the hammer with two densities
    t = [q for q in THINGS if q[1] == n][0]
    o = t[3]
    g = np.mgrid[-120:121:2.0, -120:121:2.0].reshape(2, -1).T
    k = np.array([inside(p, o) for p in g])
    g = g[k]
    w = np.ones(len(g))
    if n == 'HAMMER':
        head = g[:, 0] > 62
        w = np.where(head, 0.58 / head.sum(), 0.12 / (~head).sum())
    w = w / w.sum()
    c = w @ g
    r = g - c
    h2 = (1000 * H) ** 2 / 12
    return c, 1e-6 * np.array([w @ r[:, 1] ** 2 + h2, w @ r[:, 0] ** 2 + h2, w @ (r**2).sum(1), -w @ (r[:, 0] * r[:, 1])])


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture D1 part 2: where do I hold it?"
    "Two fingers lift six flat things. The program chooses the place."
  ]
  title "D1 part 2 - Hold it"
  basicTimeStep 4
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [
    DEF CONTACT ContactProperties { material1 "finger" material2 "thing" coulombFriction [ 0.5 ] bounce 0 softCFM 0.00005 }
    ContactProperties { material1 "table" material2 "thing" coulombFriction [ 0.4 ] bounce 0 }
  ]
}
'''
v = vp([0.10, -1.28, 0.98], [0.02, 0.02, 0.335], 0.82).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.4 castShadows FALSE }
'''
s += f'Solid {{ translation 0 0 -0.01 children [ {bx("0.36 0.42 0.47",3.0,1.6,.02)} ] name "floor" boundingObject Box {{ size 3.0 1.6 0.02 }} }}\n'
s += f'Solid {{ translation 0 0 {TOP/2} children [ {bx("0.72 0.77 0.81",1.06,.62,TOP)} ] name "table" contactMaterial "table" boundingObject Box {{ size 1.06 0.62 {TOP} }} }}\n'
LIE = {'BOOK': 0.35, 'PUCK': 0, 'HAMMER': -0.35, 'ANGLE': -0.3, 'SLICE': -0.5, 'NUT': 0.2}
for (n, d, m, o, mm), (x, y) in zip(THINGS, CENTRES):
    c, I = mid(d)
    print(d, 'middle', np.round(c, 1), 'given', mm)
    I = I * m
    if d == 'PUCK':
        vis = cy('0.04 0.54 0.56', 0.036, H)
        bo = (
            'Group { children [ '
            + ' '.join(f'Pose {{ {RZ(k*math.pi/12)} children [ Box {{ size 0.072 {.072*math.tan(math.pi/24):.5f} {H} }} ] }}' for k in range(12))
            + ' ] }'
        )
    else:
        vis = ' '.join(P(round(b[0] / 1000, 5), round(b[1] / 1000, 5), 0, bx(b[5], round(b[2] / 1000, 5), round(b[3] / 1000, 5), H), RZ(b[4])) for b in BOX[d])
        bo = (
            'Group { children [ '
            + ' '.join(
                f'Pose {{ translation {b[0]/1000:.5f} {b[1]/1000:.5f} 0 {RZ(b[4])} children [ Box {{ size {b[2]/1000:.5f} {b[3]/1000:.5f} {H} }} ] }}'
                for b in BOX[d]
            )
            + ' ] }'
        )
        if d == 'SLICE':
            pt = ' '.join(f'{p[0]/1000} {p[1]/1000} {z},' for z in (-H / 2 + 0.001, H / 2 - 0.001) for p in o)
            vis = (
                f'Shape {{ {ap(cake)} geometry IndexedFaceSet {{ coord Coordinate {{ point [ {pt} ] }} coordIndex [ 2 1 0 -1 3 4 5 -1 0 1 4 3 -1 1 2 5 4 -1 2 0 3 5 -1 ] }} }} '
                + P(round((o[1][0] - 3) / 1000, 4), 0, 0, bx('0.85 0.35 0.35', 0.0062, 0.0776, H))
            )
        if d == 'NUT':
            vis += ' ' + P(0, 0, 0.001, cy('0.13 0.19 0.24', 0.018, H))
    s += f'''DEF {d} Solid {{
  translation {x} {y} {TOP+H/2+.0003}
  rotation 0 0 1 {LIE[d]}
  children [ {vis} ]
  name "{n}"
  contactMaterial "thing"
  boundingObject {bo}
  physics Physics {{ density -1 mass {m} centerOfMass [ {mm[0]/1000:.5f} {mm[1]/1000:.5f} 0 ] inertiaMatrix [ {I[0]:.7f} {I[1]:.7f} {I[2]:.7f}, {I[3]:.7f} 0 0 ] }}
}}
'''
finger = lambda nm, sg: f'''                SliderJoint {{
                  jointParameters JointParameters {{ axis {sg} 0 0 minStop -0.005 maxStop 0.056 }}
                  device [ LinearMotor {{ name "{nm}" maxVelocity 2 maxForce 400 }} PositionSensor {{ name "{nm} position" }} ]
                  endPoint Solid {{
                    translation {-sg*.055} 0 -0.10
                    children [ {P(-sg*.005,0,.035,bx("0.13 0.19 0.24",.010,.012,.13))} {P(-sg*.002,0,-.032,bx("0.04 0.54 0.56",.0042,.0122,.030))} ]
                    name "{nm}"
                    contactMaterial "finger"
                    boundingObject Pose {{ translation {-sg*.002} 0 -0.032 children [ Box {{ size 0.004 0.012 0.030 }} ] }}
                    physics Physics {{ density -1 mass 0.2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0003 0.0003 0.0003, 0 0 0 ] }}
                  }}
                }}
'''
HZ = TOP + 0.02 + 0.10 + 0.032 + 0.2  # hand height: pads in the middle of the thing when z=-0.2
s += f'''DEF HAND Robot {{
  children [
    {P(0,.42,.78,bx("0.13 0.19 0.24",1.4,.05,.05))}
    {P(-.67,.42,.39,bx("0.13 0.19 0.24",.05,.05,.78))}
    {P(.67,.42,.39,bx("0.13 0.19 0.24",.05,.05,.78))}
    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [ LinearMotor {{ name "x" maxVelocity 3 acceleration 6 maxForce 5000 }} PositionSensor {{ name "x position" }} ]
      endPoint Solid {{
        translation 0 0 0.78
        children [
          {P(0,.12,0,bx("0.36 0.42 0.47",.07,.66,.04))}
          SliderJoint {{
            jointParameters JointParameters {{ axis 0 1 0 }}
            device [ LinearMotor {{ name "y" maxVelocity 2 maxForce 5000 }} PositionSensor {{ name "y position" }} ]
            endPoint Solid {{
              children [
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "z" maxVelocity 0.8 acceleration 5 maxForce 5000 }} PositionSensor {{ name "z position" }} ]
                  endPoint Solid {{
                    translation 0 0 {HZ-.78:.4f}
                    children [
                      {P(0,0,.20,cy("0.72 0.77 0.81",.014,.36))}
                      HingeJoint {{
                        jointParameters HingeJointParameters {{ axis 0 0 1 }}
                        device [ RotationalMotor {{ name "turn" maxVelocity 8 maxTorque 500 }} PositionSensor {{ name "turn position" }} ]
                        endPoint Solid {{
                          children [
                            {P(0,0,.01,bx("0.89 0.34 0.18",.15,.04,.03))}
{finger("left",1)}{finger("right",-1)}                          ]
                          name "hand"
                          physics Physics {{ density -1 mass 1 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.005 0.005 0.005, 0 0 0 ] }}
                        }}
                      }}
                    ]
                    name "lift"
                    physics Physics {{ density -1 mass 1 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
                  }}
                }}
              ]
              name "slide"
              physics Physics {{ density -1 mass 1 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
            }}
          }}
        ]
        name "bridge"
        physics Physics {{ density -1 mass 2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
      }}
    }}
    Display {{ name "board" width 1072 height 226 }}
  ]
  name "gripper"
  controller "hold"
  supervisor TRUE
  window "course_panel"
}}
'''
open(B + '/worlds/hold_it.wbt', 'w').write(s)
