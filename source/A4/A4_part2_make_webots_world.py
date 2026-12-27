import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math
from webots_viewpoint import vp

ST = [-0.72, -0.36, 0, 0.36, 0.72]
TOP = 0.20
ap = lambda c, r=0.8, m=0, n='': f'appearance {n}PBRAppearance {{ baseColor {c} roughness {r} metalness {m} }}'
bx = lambda c, a, b, d, **k: f'Shape {{ {ap(c,**k)} geometry Box {{ size {a} {b} {d} }} }}'
cy = lambda c, r, h, **k: f'Shape {{ {ap(c,**k)} geometry Cylinder {{ radius {r} height {h} subdivision 40 }} }}'
P = lambda x, y, z, ch, rot='': f'Pose {{ translation {x} {y} {z} {rot} children [ {ch} ] }}'
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture A4 part 2: grip firmly, but not too firmly."
    "A gripper lifts five objects of different weight, friction and strength."
  ]
  title "A4 part 2 - Gentle grip"
  basicTimeStep 4
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [
'''
MU = dict(cup=0.4, egg=0.4, block=0.5, bottle=0.35, steel=0.3)
for k, v in MU.items():
    s += f'    ContactProperties {{ material1 "finger" material2 "{k}" coulombFriction [ {v} ] bounce 0 softCFM 0.00005 }}\n'
s += '  ]\n}\n'
v = vp([0, -2.45, 0.66], [0, 0, 0.545], 0.78).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }
'''
s += f'Solid {{ translation 0 0 -0.01 children [ {bx("0.36 0.42 0.47",2.4,1.2,.02)} ] name "floor" boundingObject Box {{ size 2.4 1.2 0.02 }} }}\n'
for i, x in enumerate(ST):
    s += f'Solid {{ translation {x} 0 {TOP/2} children [ {bx("0.72 0.77 0.81",.16,.16,TOP)} ] name "table {i+1}" boundingObject Box {{ size 0.16 0.16 {TOP} }} }}\n'
H = 0.10
W = 0.06
obj = [
    ('CUP', 0.2, 'cup', P(0, 0, 0, cy('0.93 0.90 0.84', 0.03, H, n='DEF CUP_LOOK ')) + ' ' + P(0, 0, 0.035, cy('0.89 0.34 0.18', 0.0305, 0.012))),
    (
        'EGG',
        0.06,
        'egg',
        'Shape { '
        + ap('0.93 0.80 0.66', n='DEF EGG_LOOK ')
        + ' geometry Capsule { radius 0.03 height 0.022 } } '
        + P(0, 0, -0.047, cy('0.6 0.65 0.7', 0.02, 0.006)),
    ),
    ('BLOCK', 0.8, 'block', bx('0.75 0.45 0.2', W, W, H, n='DEF BLOCK_LOOK ')),
    ('BOTTLE', 0.5, 'bottle', P(0, 0, 0, cy('0.30 0.62 0.45', 0.03, H, n='DEF BOTTLE_LOOK ')) + ' ' + P(0, 0, 0.07, cy('0.30 0.62 0.45', 0.012, 0.04))),
    ('STEEL', 3.0, 'steel', bx('0.55 0.60 0.66', W, W, H, r=0.4, m=0.3, n='DEF STEEL_LOOK ')),
]
for (n, m, mat, ch), x in zip(obj, ST):
    s += f'''DEF {n} Solid {{
  translation {x} 0 {TOP+H/2+.0005}
  children [ {ch} ]
  name "{n.lower()}"
  contactMaterial "{mat}"
  boundingObject Box {{ size {W} {W} {H} }}
  physics Physics {{ density -1 mass {m} centerOfMass [ 0 0 0 ] inertiaMatrix [ {m*.0012:.6f} {m*.0012:.6f} {m*.0006:.6f}, 0 0 0 ] }}
}}
'''
finger = lambda nm, sg: f'''            SliderJoint {{
              jointParameters JointParameters {{ axis {sg} 0 0 minStop -0.005 maxStop 0.055 }}
              device [ LinearMotor {{ name "{nm}" maxVelocity 2 maxForce 600 }} PositionSensor {{ name "{nm} position" }} ]
              endPoint Solid {{
                translation {-sg*.075} 0 -0.10
                children [ {bx("0.13 0.19 0.24",.02,.05,.13)} Pose {{ translation {sg*.011} 0 -0.045 children [ {bx("0.04 0.54 0.56",.004,.05,.04)} ] }} ]
                name "{nm}"
                contactMaterial "finger"
                boundingObject Pose {{ translation {sg*.0115} 0 -0.045 children [ Box {{ size 0.003 0.05 0.04 }} ] }}
                physics Physics {{ density -1 mass 0.3 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0005 0.0005 0.0005, 0 0 0 ] }}
              }}
            }}
'''
s += f'''DEF GRIPPER Robot {{
  translation 0 0 0
  children [
    {P(0,0,.86,bx("0.13 0.19 0.24",2.1,.05,.05))}
    {P(-1.02,0,.43,bx("0.13 0.19 0.24",.05,.05,.86))}
    {P(1.02,0,.43,bx("0.13 0.19 0.24",.05,.05,.86))}
    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [ LinearMotor {{ name "carriage" maxVelocity 3 acceleration 4 maxForce 5000 }} PositionSensor {{ name "carriage position" }} ]
      endPoint Solid {{
        translation {ST[0]} 0 0.86
        children [
          {bx("0.36 0.42 0.47",.12,.09,.09)}
          SliderJoint {{
            jointParameters JointParameters {{ axis 0 0 1 }}
            device [ LinearMotor {{ name "lift" maxVelocity 3 maxForce 5000 }} PositionSensor {{ name "lift position" }} ]
            endPoint Solid {{
              translation 0 0 -0.26
              children [
                {P(0,0,.16,bx("0.95 0.66 0.23",.03,.03,.36))}
                {P(0,0,-.02,bx("0.89 0.34 0.18",.19,.06,.05))}
{finger("left",1)}{finger("right",-1)}              ]
              name "hand"
              physics Physics {{ density -1 mass 2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
            }}
          }}
        ]
        name "carriage"
        physics Physics {{ density -1 mass 3 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
      }}
    }}
    Display {{ name "board" width 860 height 220 }}
  ]
  name "gripper"
  controller "grip"
  supervisor TRUE
  window "course_panel"
}}
'''
open((ROOT + '/webots_exercises/A4_2_gentle_grip/worlds/gentle_grip.wbt'), 'w').write(s)
