import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp

P = lambda c, r=0.9: f'appearance PBRAppearance {{ baseColor {c} roughness {r} metalness 0 }}'


def box(x, y, z, sx, sy, sz, c):
    return f'Pose {{ translation {x} {y} {z} children [ Shape {{ {P(c)} geometry Box {{ size {sx} {sy} {sz} }} }} ] }}\n'


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C2 part 2: trained in one world, used in another."
    "A cart learns in a small Python simulation how to deliver parcels. This world is the test world. It plays the role of reality."
  ]
  title "C2 part 2 - Two worlds"
  basicTimeStep 10
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
}
'''
s += 'Viewpoint {\n  ' + '\n  '.join(vp([0.72, -2.75, 1.35], [0.72, 0.02, 0.42], 1.0).split(';')) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }
'''
s += box(0.75, 0.15, -0.01, 3.0, 1.5, 0.02, '0.36 0.42 0.47') + box(0.75, 0, 0.012, 2.3, 0.05, 0.024, '0.13 0.19 0.24')
s += '# the shelf: the front of the cart must stop at the green line, 15 cm before it\n' + box(1.83, 0, 0.21, 0.10, 0.7, 0.42, '0.50 0.30 0.20')
s += box(1.63, 0, 0.001, 0.014, 0.6, 0.004, '0.18 0.62 0.36')
s += '''DEF CART Robot {
  children [
    SliderJoint {
      jointParameters JointParameters { axis 1 0 0 }
      device [
        LinearMotor { name "drive" maxVelocity 10 maxForce 1000 }
        PositionSensor { name "position" }
      ]
      endPoint DEF BODY Solid {
        translation 0 0 0.10
        children [
          Shape { appearance PBRAppearance { baseColor 0.04 0.54 0.56 roughness 0.5 metalness 0 } geometry Box { size 0.26 0.2 0.08 } }
          Pose { translation 0.08 0.105 -0.045 rotation 1 0 0 1.5708 children [ DEF WHEEL Shape { appearance PBRAppearance { baseColor 0.13 0.19 0.24 roughness 0.5 metalness 0 } geometry Cylinder { radius 0.045 height 0.025 } } ] }
          Pose { translation -0.08 0.105 -0.045 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
          Pose { translation 0.08 -0.105 -0.045 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
          Pose { translation -0.08 -0.105 -0.045 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
          DEF PARCEL Pose { translation 0 0 0.04 children [ Shape { appearance PBRAppearance { baseColor 0.95 0.66 0.23 roughness 0.8 metalness 0 } geometry DEF PARCEL_BOX Box { size 0.2 0.16 0.002 } } ] }
        ]
        name "cart"
        physics DEF BODY_PHYSICS Physics { density -1 mass 2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.02 0.02 0.02 0 0 0 ] }
      }
    }
    Display { name "board" width 600 height 215 }
  ]
  name "delivery cart"
  controller "deliver"
  supervisor TRUE
  window "course_panel"
}
'''
open((ROOT + '/webots_exercises/C2_2_two_worlds/worlds/two_worlds.wbt'), 'w').write(s)
