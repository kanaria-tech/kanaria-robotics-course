import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math

B = ROOT + '/webots_exercises/D3_1_birthday_cake/'


def app(c, r=0.6, e=None):
    return f'appearance PBRAppearance {{ baseColor {c} roughness {r} metalness 0 ' + (f'emissiveColor {e} ' if e else '') + '}'


def cyl(p, r, h, c, ro=0.6, e=None, extra=''):
    return f'Pose {{ translation {p[0]} {p[1]} {p[2]} {extra} children [ Shape {{ {app(c,ro,e)} geometry Cylinder {{ radius {r} height {h} subdivision {64 if r>.1 else 24} }} }} ] }}\n'


def box(p, s, c, ro=0.6):
    return f'Pose {{ translation {p[0]} {p[1]} {p[2]} children [ Shape {{ {app(c,ro)} geometry Box {{ size {s[0]} {s[1]} {s[2]} }} }} ] }}\n'


def sph(p, r, c, ro=0.5, e=None):
    return f'Pose {{ translation {p[0]} {p[1]} {p[2]} children [ Shape {{ {app(c,ro,e)} geometry Sphere {{ radius {r} subdivision 3 }} }} ] }}\n'


def cone(p, r, h, c, e=None):
    return f'Pose {{ translation {p[0]} {p[1]} {p[2]} children [ Shape {{ {app(c,.5,e)} geometry Cone {{ bottomRadius {r} height {h} }} }} ] }}\n'


W = '0.96 0.94 0.90'
TEAL = '0.04 0.54 0.56'
INK = '0.13 0.19 0.24'
LG = '0.93 0.94 0.95'
OR = '0.89 0.34 0.18'
VI = '0.36 0.32 0.72'
AM = '0.95 0.66 0.23'
COL = [OR, TEAL, VI, AM]
cake = (
    cyl((0, 0, 0.006), 0.15, 0.012, '0.80 0.84 0.87', 0.3) + cyl((0, 0, 0.042), 0.112, 0.06, '0.55 0.33 0.22', 0.8) + cyl((0, 0, 0.081), 0.114, 0.018, W, 0.7)
)
for i in range(24):
    a = 2 * math.pi * i / 24
    cake += sph((round(0.108 * math.cos(a), 4), round(0.108 * math.sin(a), 4), 0.090), 0.010, W, 0.7)
for i in range(16):
    a = 2 * math.pi * (i + 0.5) / 16
    cake += sph((round(0.112 * math.cos(a), 4), round(0.112 * math.sin(a), 4), 0.040), 0.007, OR if i % 2 else AM, 0.5)
cake += sph((0, 0, 0.100), 0.018, OR, 0.4)
for i in range(12):
    a = 2 * math.pi * i / 12
    x, y = round(0.085 * math.cos(a), 5), round(0.085 * math.sin(a), 5)
    cake += cyl((x, y, 0.115), 0.0045, 0.05, COL[i % 4], 0.5) + cyl((x, y, 0.143), 0.001, 0.008, '0.1 0.1 0.1')
    cake += (
        f'DEF FLAME{i} Pose {{ translation {x} {y} -1 children [ '
        + f'Pose {{ children [ Shape {{ {app("1 0.75 0.2",.5,"1 0.62 0.12")} geometry Sphere {{ radius 0.0062 subdivision 3 }} }} ] }} Pose {{ translation 0 0 0.009 children [ Shape {{ {app("1 0.8 0.3",.5,"1 0.72 0.2")} geometry Cone {{ bottomRadius 0.0050 height 0.017 }} }} ] }} ] }}\n'
    )
arm = cyl((0, 0, 0.17), 0.055, 0.34, INK, 0.5)
hand = (
    cyl((0, 0, -0.06), 0.009, 0.22, '0.62 0.67 0.71', 0.3)
    + cyl((0, 0, -0.175), 0.006, 0.03, INK)
    + cyl((0, 0, -0.196), 0.0022, 0.016, '0.8 0.65 0.45')
    + sph((0, 0, -0.2045), 0.0050, '1 0.7 0.2', 0.5, '1 0.55 0.1')
    + cone((0, 0, -0.197), 0.0040, 0.012, '1 0.8 0.3', '1 0.7 0.2')
)
w = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture D3 part 1: the birthday cake."
    "A robot arm lights twelve candles. Its movements are written as tokens, like the words of a language model."
  ]
  title "D3 part 1 - The birthday cake"
  basicTimeStep 20
  coordinateSystem "ENU"
}}
Viewpoint {{
  VIEW
}}
Background {{ skyColor [ 0.22 0.28 0.36 ] luminosity 0.55 }}
DirectionalLight {{ ambientIntensity 0.45 direction -0.5 0.45 -1 intensity 1.35 castShadows FALSE }}
{box((.25,0,-.02),(1.0,1.1,.04),'0.45 0.29 0.18',.7).strip()}
DEF CAKE Pose {{
  translation 0.34 0 0
  children [
{cake}  ]
}}
DEF ARM Robot {{
  children [
    {arm}
    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 0 1 }}
      device [ RotationalMotor {{ name "shoulder" maxVelocity 60 maxTorque 1000 controlPID 50 0 0 }} PositionSensor {{ name "q1" }} ]
      endPoint Solid {{
        translation 0 0 0.37
        children [
          {box((.15,0,0),(.30,.06,.05),LG,.4)}{cyl((0,0,0),.045,.06,TEAL,.4)}{cyl((.3,0,0),.032,.052,TEAL,.4)}
          HingeJoint {{
            jointParameters HingeJointParameters {{ axis 0 0 1 anchor 0.3 0 0 }}
            device [ RotationalMotor {{ name "elbow" maxVelocity 60 maxTorque 1000 controlPID 50 0 0 }} PositionSensor {{ name "q2" }} ]
            endPoint Solid {{
              translation 0.3 0 0.045
              children [
                {box((.125,0,0),(.25,.05,.04),LG,.4)}{cyl((0,0,0),.034,.045,TEAL,.4)}{cyl((.25,0,0),.028,.09,INK,.4)}
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "lift" maxVelocity 5 maxForce 1000 controlPID 50 0 0 }} PositionSensor {{ name "z" }} ]
                  endPoint Solid {{
                    translation 0.25 0 0
                    children [
                      {hand}
                    ]
                    name "hand"
                  }}
                }}
              ]
              name "forearm"
            }}
          }}
        ]
        name "upper arm"
      }}
    }}
    Display {{ name "screen" width 760 height 300 }}
  ]
  name "arm"
  controller "candles"
  supervisor TRUE
  window "course_panel"
}}
'''
import sys
from webots_viewpoint import vp

w = w.replace('VIEW', '\n  '.join(vp((1.10, -0.86, 0.86), (0.20, 0.02, 0.17), 0.62).split(';')))
open(B + 'worlds/birthday_cake.wbt', 'w').write(w)
