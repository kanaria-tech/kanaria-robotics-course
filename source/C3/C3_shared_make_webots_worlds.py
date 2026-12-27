import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp
import cv2

EX = ROOT + '/webots_exercises/'
AP = lambda col, ro=0.9: f'PBRAppearance {{ baseColor {col} roughness {ro} metalness 0 }}'


def solid(name, x, y, z, sx, sy, sz, col, extra=''):
    return f'DEF {name} Solid {{ translation {x} {y} {z} children [ Shape {{ appearance {AP(col)} geometry Box {{ size {sx} {sy} {sz} }} }} {extra} ] name "{name.lower()}" boundingObject Box {{ size {sx} {sy} {sz} }} }}\n'


def head(info, title, step, V):
    return f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [ {" ".join(chr(34)+i+chr(34) for i in info)} ]
  title "{title}"
  basicTimeStep {step}
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [ ContactProperties {{ material2 "caster" coulombFriction [ 0 ] }} ContactProperties {{ material2 "wheel" coulombFriction [ 2 ] bounce 0 }} ]
}}
Viewpoint {{
  {V.replace(";",chr(10)+"  ")}
}}
'''


def robot(x, y, a, controller, name, sup, devices, rl=0.04, rr=0.04, board=''):
    def wheel(s, nm, r):
        return f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0 {s*.1} 0.04 }}
      device [ RotationalMotor {{ name "{nm} motor" maxVelocity 20 maxTorque 2 }} PositionSensor {{ name "{nm} encoder" }} ]
      endPoint Solid {{ translation 0 {s*.1} 0.04 rotation 1 0 0 1.5708 name "{nm} wheel" contactMaterial "wheel"
        children [ Shape {{ appearance {AP('0.89 0.34 0.18',.6)} geometry DEF W{nm[0].upper()} Cylinder {{ radius {r} height 0.02 }} }} ] boundingObject USE W{nm[0].upper()} physics Physics {{ density -1 mass 0.1 }} }}
    }}
'''

    cast = (
        lambda s, i: f'    Solid {{ translation {s*.085} 0 0.0135 name "caster {i}" contactMaterial "caster" children [ Shape {{ appearance {AP("0.5 0.5 0.5")} geometry DEF BALL{i} Sphere {{ radius 0.0135 }} }} ] boundingObject USE BALL{i} physics Physics {{ density -1 mass 0.05 }} }}\n'
    )
    return f'''DEF ROBOT Robot {{
  translation {x} {y} 0
  rotation 0 0 1 {a}
  children [
    Pose {{ translation 0 0 0.075 children [ Shape {{ appearance {AP('0.13 0.19 0.24',.5)} geometry Cylinder {{ radius 0.11 height 0.07 }} }} ] }}
    Pose {{ translation 0 0 0.12 children [ Shape {{ appearance {AP('0.04 0.54 0.56',.5)} geometry Cylinder {{ radius 0.08 height 0.02 }} }} ] }}
{wheel(1,'left',rl)}{wheel(-1,'right',rr)}{cast(1,1)}{cast(-1,2)}{devices}
{board}  ]
  name "{name}"
  boundingObject Pose {{ translation 0 0 0.075 children [ Cylinder {{ radius 0.11 height 0.07 }} ] }}
  physics Physics {{ density -1 mass 1.5 centerOfMass [ 0 0 0.05 ] }}
  controller "{controller}"
  {"supervisor TRUE" if sup else ""}
  window "course_panel"
}}
'''


# ---- tags from the public ArUco dictionary 4x4_50, built from thin boxes
D = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)


def bits(i):
    m = cv2.aruco.generateImageMarker(D, i, 60, borderBits=1)
    return [[int(m[r * 10 + 5, c * 10 + 5] > 127) for c in range(6)] for r in range(6)]


def tag(i, x, y, z, size, nm):
    """panel in the plane x = const, seen from smaller x"""
    B = bits(i)
    s = size / 6
    q = []
    for r in range(6):
        c = 0
        while c < 6:
            if B[r][c] == 0:
                c1 = c
                while c1 < 6 and B[r][c1] == 0:
                    c1 += 1
                yc = size / 2 - (c + c1) / 2 * s
                zc = size / 2 - (r + 0.5) * s
                q.append(
                    f'Pose {{ translation -0.004 {yc:.4f} {zc:.4f} children [ Shape {{ appearance USE INK geometry Box {{ size 0.004 {(c1-c)*s+.0006:.4f} {s+.0006:.4f} }} }} ] }}'
                )
                c = c1
            else:
                c += 1
    return (
        f'DEF {nm} Pose {{ translation {x} {y} {z} children [ Shape {{ appearance {AP("0.95 0.95 0.95")} geometry Box {{ size 0.006 {size*1.5} {size*1.5} }} }}\n'
        + '\n'.join(q)
        + ' ] }\n'
    )


if __name__ == '__main__':
    print('codes', {i: ''.join(str(b) for r in bits(i)[1:5] for b in r[1:5]) for i in (3, 7)})
    s = head(
        [
            "Introduction to Robotics, lecture C3 part 1: find the dock.",
            "A robot sees two markers with its camera, calculates where it stands, and drives to the charging station.",
        ],
        "C3 part 1 - Find the dock",
        16,
        vp([-0.55, -2.55, 1.9], [1.55, 0.10, 0.12], 0.80),
    )
    s += 'Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }\nDEF LAMP DirectionalLight { ambientIntensity 0.6 direction 0.8 0.35 -0.9 intensity 1.4 castShadows FALSE }\n'
    s += f'DEF INK_HOLDER Pose {{ translation 0 0 -1 children [ Shape {{ appearance DEF INK {AP("0.02 0.02 0.03")} geometry Box {{ size 0.01 0.01 0.01 }} }} ] }}\n'
    s += solid('FLOOR', 1.3, 0, -0.01, 4.0, 3.4, 0.02, '0.50 0.56 0.60') + solid('WALL', 3.05, 0, 0.4, 0.1, 3.4, 0.8, '0.86 0.89 0.90')
    s += (
        solid('DOCK', 2.93, 0.35, 0.05, 0.14, 0.34, 0.10, '0.18 0.62 0.36')
        + tag(7, 2.86, 0.35, 0.24, 0.16, 'TAG7')
        + f'Pose {{ translation 2.90 0.35 0.24 children [ Shape {{ appearance {AP("0.18 0.62 0.36")} geometry Box {{ size 0.07 0.28 0.28 }} }} ] }}\n'
    )
    s += solid('SHELF', 2.90, -0.95, 0.25, 0.2, 0.5, 0.5, '0.75 0.45 0.2') + tag(3, 2.795, -0.95, 0.24, 0.16, 'TAG3')
    s += f'Pose {{ translation 2.5 0.35 0.0005 children [ Shape {{ appearance {AP("0.18 0.62 0.36")} geometry Box {{ size 0.02 0.34 0.001 }} }} ] }}\n'
    cam = '''    Camera { translation 0.10 0 0.20 name "camera" fieldOfView 1.0472 width 320 height 240 near 0.02 children [ Pose { translation -0.02 0 0 children [ Shape { appearance %s geometry Box { size 0.035 0.05 0.04 } } ] } Pose { translation -0.02 0 -0.045 children [ Shape { appearance %s geometry Box { size 0.02 0.02 0.07 } } ] } ] }
    Display { name "board" width 840 height 240 }''' % (
        AP('0.95 0.66 0.23'),
        AP('0.13 0.19 0.24'),
    )
    s += robot(0, -0.45, 0, 'dock', 'robot with a camera', True, cam)
    open(EX + 'C3_1_find_the_dock/worlds/find_the_dock.wbt', 'w').write(s)
    # ---- exercise 2
    s = head(
        [
            "Introduction to Robotics, lecture C3 part 2: how sure are you?",
            "A robot counts its wheels and measures distances to four radio beacons. A Kalman filter estimates where it is.",
        ],
        "C3 part 2 - How sure are you?",
        16,
        vp([0, -5.6, 5.2], [0, -0.25, 0], 0.80),
    )
    s += 'Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }\nDirectionalLight { ambientIntensity 0.6 direction 0.35 0.6 -1 intensity 1.4 castShadows FALSE }\n'
    s += solid('FLOOR', 0, 0, -0.01, 6.4, 4.4, 0.02, '0.50 0.56 0.60')
    for i, (x, y) in enumerate(((-3, -2), (3, -2), (3, 2), (-3, 2))):
        s += f'DEF BEACON{i} Pose {{ translation {x} {y} 0.3 children [ Shape {{ appearance {AP("0.13 0.19 0.24")} geometry Cylinder {{ radius 0.03 height 0.6 }} }} Pose {{ translation 0 0 0.33 children [ Shape {{ appearance PBRAppearance {{ baseColor 0.36 0.32 0.72 roughness 0.6 metalness 0 }} geometry Sphere {{ radius 0.08 }} }} ] }} ] }}\n'
    s += robot(-1.5, -1.2, 0, 'estimate', 'robot with wheel counters', True, '    Display { name "board" width 640 height 440 }', 0.04, 0.0402)
    open(EX + 'C3_2_how_sure/worlds/how_sure.wbt', 'w').write(s)
