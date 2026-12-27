import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, pickle, numpy as np, cv2, os, struct

sys.path[:0] = [(ROOT + '/D4'), (ROOT + '/lib')]
import D4_part2_sign_reader_training as signs
from D4_part2_sign_reader_training import MLP, Adam, draw, ARROW
import __main__

__main__.MLP = MLP
__main__.Adam = Adam
from webots_viewpoint import vp

P = ROOT + '/webots_exercises/D4_2_sign_reader/'
C = P + 'controllers/sign_reader/'
for d in ('worlds/textures', 'controllers/sign_reader'):
    os.makedirs(P + d, exist_ok=True)
SIDES = [1, -1, -1, 1, 1, -1, 1, -1, -1, 1]
GAP = 2.4
X0 = 2.4  # +1 = left
r = np.random.default_rng(12)
for i, s in enumerate(SIDES):
    im = draw(ARROW * [1 if s > 0 else -1, 1], r, S=128, ang=5)
    cv2.imwrite(P + f'worlds/textures/sign_{i+1}.png', im)
ap = lambda c, ro=0.7, tr=0: f'appearance PBRAppearance {{ baseColor {c[0]} {c[1]} {c[2]} roughness {ro} metalness 0 }}'
T = (0.04, 0.54, 0.56)
K = (0.13, 0.19, 0.24)
V = (0.36, 0.32, 0.72)
O = (0.89, 0.34, 0.18)
Y = (0.95, 0.66, 0.23)
W = (0.93, 0.95, 0.96)
G = (0.5, 0.56, 0.6)
F = [(0.62, 0.67, 0.72), (0.75, 0.79, 0.82)]


def box(x, y, z, sx, sy, sz, c):
    return f'Pose {{ translation {x:.3f} {y:.3f} {z:.3f} children [ Shape {{ {ap(c)} geometry Box {{ size {sx} {sy} {sz} }} }} ] }}\n'


def cyl(x, y, z, rr, h, c, rot=''):
    return f'Pose {{ translation {x} {y} {z} {rot} children [ Shape {{ {ap(c)} geometry Cylinder {{ radius {rr} height {h} }} }} ] }}\n'


def gate(i, x, s):
    t = (
        box(x, 0.75, 0.36, 0.03, 0.03, 0.72, G)
        + box(x, -0.75, 0.36, 0.03, 0.03, 0.72, G)
        + box(x, 0, 0.72, 0.03, 1.53, 0.03, G)
        + box(x + 0.012, 0, 0.50, 0.012, 0.38, 0.38, (1, 0.42, 0))
        + box(x, 0.10, 0.70, 0.01, 0.01, 0.06, G)
        + box(x, -0.10, 0.70, 0.01, 0.01, 0.06, G)
    )
    q = 0.155
    z = 0.50
    t += f'''Shape {{ appearance PBRAppearance {{ baseColorMap ImageTexture {{ url "textures/sign_{i+1}.png" }} roughness 1 metalness 0 }}
  geometry IndexedFaceSet {{ coord Coordinate {{ point [ {x} {q} {z-q}, {x} {-q} {z-q}, {x} {-q} {z+q}, {x} {q} {z+q} ] }} texCoord TextureCoordinate {{ point [ 0 0, 1 0, 1 1, 0 1 ] }} coordIndex [ 0 1 2 3 -1 ] texCoordIndex [ 0 1 2 3 -1 ] }} }}
'''
    k = 0
    for yy in (0.20, 0.48):
        for zz in (0.075, 0.226):
            t += f'DEF BLOCK_{i}_{k} Solid {{ translation {x+.12:.3f} {-s*yy:.3f} {zz} children [ Shape {{ {ap(F[(k+i)%2])} geometry Box {{ size .14 .27 .148 }} }} ] name "foam {i}-{k}" boundingObject Box {{ size .14 .27 .148 }} physics Physics {{ density -1 mass 0.08 }} }}\n'
            k += 1
    return t


g = ''.join(gate(i, X0 + i * GAP, s) for i, s in enumerate(SIDES))
L = X0 + 10 * GAP + 1.5
marks = ''.join(box(0.6 * i, 0, 0.0006, 0.3, 0.02, 0.001, (0.85, 0.87, 0.89)) for i in range(int(L / 0.6)))
hills = ''.join(
    cyl(round(1.3 + i * 2.1, 2), y, 0.25, 0.05, 0.5, (0.45, 0.36, 0.28))
    + f'Pose {{ translation {1.3+i*2.1:.2f} {y} .8 children [ Shape {{ {ap((.30,.55,.38))} geometry Cone {{ bottomRadius .38 height .95 }} }} ] }}\n'
    for i in range(13)
    for y in (1.75,)
)


def wheel(s):
    y = s * 0.085
    n = 'left' if s > 0 else 'right'
    return f'''HingeJoint {{ jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0 {y} 0 }}
      device [ RotationalMotor {{ name "{n} motor" maxVelocity 100 maxTorque 5 }} ]
      endPoint Solid {{ translation 0 {y} 0 rotation 1 0 0 1.5708
        children [ Shape {{ {ap(K)} geometry Cylinder {{ radius 0.04 height 0.025 subdivision 32 }} }} {box(0,0,0,.05,.012,.027,Y)} ]
        name "{n} wheel" contactMaterial "tyre" boundingObject Cylinder {{ radius 0.04 height 0.025 subdivision 32 }}
        physics Physics {{ density -1 mass 0.1 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.00005 0.00005 0.0001 0 0 0 ] }} }} }}
'''


v = vp((-1.75, -1.35, 1.35), (1.0, 0.05, 0.22), 0.80).replace(';', '\n  ')
w = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture D4 part 2: read the sign in time."
    "A cart reads arrows with its camera. Its computer is slow. Find out what takes the time."
  ]
  title "D4 part 2 - Read the sign in time"
  basicTimeStep 10
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [ ContactProperties {{ material1 "tyre" coulombFriction [ 3 ] bounce 0 }} ContactProperties {{ material1 "slide" coulombFriction [ 0 ] bounce 0 }} ContactProperties {{ coulombFriction [ 0.4 ] bounce 0.2 }} ]
}}
Viewpoint {{
  {v}
  follow "sign reader"
  followType "Tracking Shot"
}}
Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.8 }}
DirectionalLight {{ ambientIntensity 0.7 direction 0.75 0.35 -0.9 intensity 1.4 castShadows FALSE }}
Solid {{
  translation {L/2-1:.2f} 0 -0.01
  children [ Shape {{ {ap((.36,.42,.47),.9)} geometry Box {{ size {L+2:.2f} 1.7 0.02 }} }} Pose {{ translation 0 0 -0.004 children [ Shape {{ {ap((.62,.74,.62),.9)} geometry Box {{ size {L+6:.2f} 7 0.02 }} }} ] }} ]
  name "road"
  boundingObject Box {{ size {L+2:.2f} 6 0.02 }}
}}
{marks}{hills}{g}
DEF ROBOT Robot {{
  translation 0 0 0.04
  children [
    {box(.01,0,.035,.19,.135,.06,T)}{box(-.02,0,.082,.11,.10,.035,V)}{cyl(.07,0,.115,.008,.10,K)}{box(.075,0,.17,.035,.06,.04,K)}{wheel(1)}{wheel(-1)}
    Camera {{ translation .10 0 .17 rotation 0 1 0 -0.10 name "camera" fieldOfView 1.05 width 160 height 120 noise 0.02 }}
    GPS {{ name "gps" }}
    InertialUnit {{ name "imu" }}
    Display {{ name "board" width 1050 height 220 }}
  ]
  name "sign reader"
  boundingObject Group {{ children [ Pose {{ translation .01 0 .05 children [ Box {{ size .19 .135 .09 }} ] }} DEF BALL Pose {{ translation .085 0 -.02 children [ Sphere {{ radius .02 }} ] }} Pose {{ translation -.08 0 -.02 children [ Sphere {{ radius .02 }} ] }} ] }}
  contactMaterial "slide"
  physics Physics {{ density -1 mass 2 centerOfMass [ 0 0 0.0 ] inertiaMatrix [ 0.01 0.01 0.01 0 0 0 ] }}
  controller "sign_reader"
  supervisor TRUE
  window "course_panel"
}}
'''
open(P + 'worlds/sign_reader.wbt', 'w').write(w)
# ---------- networks as files
f = pickle.load(open(ROOT + '/D4/intermediate/net_float.pkl', 'rb'))
W = []
B = []
for l in range(3):
    k = f.g[l] / np.sqrt(f.va[l])
    W.append((f.W[l] * k).T.astype('<f4'))
    B.append((f.b[l] - f.mu[l] * k).astype('<f4'))  # batch norm folded into the weights
with open(C + 'float_network.bin', 'wb') as h:
    [h.write(w.tobytes() + b.tobytes()) for w, b in zip(W, B)]
with open(C + 'int8_network.bin', 'wb') as h:
    for w, b in zip(W, B):
        s = abs(w).max() / 127
        h.write(struct.pack('<f', s) + np.round(w / s).astype('i1').tobytes() + b.tobytes())
m = pickle.load(open(ROOT + '/D4/intermediate/net_binary.pkl', 'rb'))
out = b''
TH = []
BW = []
for l in range(3):
    s = np.sign(m.g[l])
    w = signs.sgn(m.W[l]) * s
    g = abs(m.g[l])
    n = w.shape[0]
    th = m.mu[l] * s - m.b[l] * np.sqrt(m.va[l]) / g  # u>=0  <=>  z>=th   (z = 2*agree-n)
    BW.append(w.T > 0)
    if l < 2:
        a = np.ceil((th + n) / 2 - 1e-9).astype(int)
        TH.append(a)
    else:
        SC = 2 * g / np.sqrt(m.va[l])
        OF = m.b[l] - (m.mu[l] * s + n) * g / np.sqrt(m.va[l])


def pack(b):
    return int(''.join('1' if x else '0' for x in b), 2).to_bytes(len(b) // 8, 'big')


with open(C + 'binary_network.bin', 'wb') as h:
    for l in range(3):
        for k, row in enumerate(BW[l]):
            h.write(pack(row) + (struct.pack('<H', int(np.clip(TH[l][k], 0, 65535))) if l < 2 else struct.pack('<ff', SC[k], OF[k])))
print(
    {n: os.path.getsize(C + n) for n in ('float_network.bin', 'int8_network.bin', 'binary_network.bin')},
    'thresholds',
    TH[0].min(),
    TH[0].max(),
    TH[1].min(),
    TH[1].max(),
)
