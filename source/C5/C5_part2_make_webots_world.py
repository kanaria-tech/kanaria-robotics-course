import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp

D = ROOT + '/webots_exercises/C5_2_clean_the_room/'
sys.path.insert(0, D + 'controllers/clean')
ap = lambda c, r=0.85: f'PBRAppearance {{ baseColor {c} roughness {r} metalness 0 }}'


def solid(n, x, y, z, sx, sy, sz, c):
    return f'Solid {{ translation {x:.3f} {y:.3f} {z:.3f} children [ Shape {{ appearance {ap(c)} geometry Box {{ size {sx:.3f} {sy:.3f} {sz:.3f} }} }} ] name "{n}" }}\n'


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C5 part 2: clean the whole room."
    "The floor shows how often the brush has been there."
  ]
  title "C5 part 2 - Clean the room"
  basicTimeStep 40
  coordinateSystem "ENU"
}
'''
s += 'Viewpoint {\n  ' + '\n  '.join(vp([2.0, -2.3, 6.7], [2.0, 1.85, 0], 0.92).split(';')) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }
DirectionalLight { ambientIntensity 0.6 direction 0.3 0.5 -1 intensity 1.3 castShadows FALSE }
'''
W = '0.86 0.89 0.91'
for n, x, y, a, b in (('south', 2.5, -0.05, 5.2, 0.1), ('north', 2.5, 4.05, 5.2, 0.1), ('west', -0.05, 2, 0.1, 4), ('east', 5.05, 2, 0.1, 4)):
    s += solid(n, x, y, 0.10, a, b, 0.2, W)
s += solid('cupboard', 4.1, 3.25, 0.20, 1.8, 1.5, 0.4, '0.09 0.42 0.45') + solid('chest', 1.8, 1.65, 0.12, 0.6, 0.5, 0.24, '0.95 0.66 0.23')
s += '''DEF ROOM Robot {
  children [
    Display {
      translation 2.5 2 0
      children [
        Shape {
          appearance PBRAppearance { baseColorMap ImageTexture { } roughness 1 metalness 0 }
          geometry Plane { size 5 4 }
        }
      ]
      name "floor"
      width 500
      height 400
    }
    DEF CLEANER Pose {
      translation 0.3 0.3 0
      children [
        Pose { translation 0 0 0.055 children [ Shape { appearance %s geometry Cylinder { radius 0.17 height 0.08 } } ] }
        Pose { translation 0 0 0.10 children [ Shape { appearance %s geometry Cylinder { radius 0.05 height 0.02 } } ] }
        Pose { translation 0.12 0 0.10 children [ Shape { appearance %s geometry Box { size 0.03 0.10 0.02 } } ] }
        Pose { translation 0 0 0.012 children [ Shape { appearance %s geometry Box { size 0.05 0.30 0.02 } } ] }
      ]
    }
  ]
  name "room"
  controller "clean"
  supervisor TRUE
  window "course_panel"
}
''' % (ap('0.13 0.19 0.24'), ap('0.89 0.34 0.18'), ap('0.95 0.66 0.23'), ap('0.89 0.34 0.18'))
open(D + 'worlds/clean_the_room.wbt', 'w').write(s)
