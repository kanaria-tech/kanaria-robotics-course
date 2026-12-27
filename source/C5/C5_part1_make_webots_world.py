import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp

D = ROOT + '/webots_exercises/C5_1_through_the_labyrinth/'
sys.path.insert(0, D + 'controllers/way')
from tools import WALLS

ap = lambda c, r=0.85: f'PBRAppearance {{ baseColor {c} roughness {r} metalness 0 }}'


def solid(n, x, y, z, sx, sy, sz, c, d=''):
    return f'{d}Solid {{ translation {x:.3f} {y:.3f} {z:.3f} children [ Shape {{ appearance {ap(c)} geometry Box {{ size {sx:.3f} {sy:.3f} {sz:.3f} }} }} ] name "{n}" }}\n'


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C5 part 1: find a way through the labyrinth."
    "The floor shows what the search looks at. Then the robot drives the path."
  ]
  title "C5 part 1 - Through the labyrinth"
  basicTimeStep 20
  coordinateSystem "ENU"
}
'''
s += 'Viewpoint {\n  ' + '\n  '.join(vp([3.0, -3.3, 6.3], [3.0, 2.35, 0], 0.98).split(';')) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }
DirectionalLight { ambientIntensity 0.6 direction 0.3 0.5 -1 intensity 1.3 castShadows FALSE }
'''
W = '0.86 0.89 0.91'
for i, (x0, y0, x1, y1) in enumerate(WALLS):
    s += solid(f'wall {i+1}', (x0 + x1) / 2, (y0 + y1) / 2, 0.15, x1 - x0, y1 - y0, 0.3, W if min(x1 - x0, y1 - y0) < 0.15 else '0.09 0.42 0.45')
for n, x, y, a, b in (('south', 3, -0.05, 6.2, 0.1), ('north', 3, 4.05, 6.2, 0.1), ('west', -0.05, 2, 0.1, 4), ('east', 6.05, 2, 0.1, 4)):
    s += solid(n, x, y, 0.15, a, b, 0.3, W)
s += solid('surprise', 3.05, -1.2, 0.15, 0.4, 0.5, 0.3, '0.95 0.66 0.23', 'DEF SURPRISE ')
s += '''DEF START Pose { translation 0.55 0.55 0.004 children [ Shape { appearance %s geometry Cylinder { radius 0.17 height 0.004 } } ] }
DEF GOAL Pose { translation 5.45 0.55 0.004 children [ Shape { appearance %s geometry Cylinder { radius 0.17 height 0.004 } } ] }
DEF HALL Robot {
  children [
    Display {
      translation 3 2 0
      children [
        Shape {
          appearance PBRAppearance { baseColorMap ImageTexture { } roughness 1 metalness 0 }
          geometry Plane { size 6 4 }
        }
      ]
      name "floor"
      width 360
      height 240
    }
    DEF CAR Pose {
      translation 0.55 0.55 0
      children [
        Pose { translation 0 0 0.07 children [ Shape { appearance %s geometry Cylinder { radius 0.12 height 0.08 } } ] }
        Pose { translation 0 0 0.125 children [ Shape { appearance %s geometry Cylinder { radius 0.05 height 0.04 } } ] }
        Pose { translation 0.09 0 0.115 children [ Shape { appearance %s geometry Box { size 0.03 0.06 0.02 } } ] }
        Pose { translation 0 0.115 0.04 rotation 1 0 0 1.5708 children [ DEF WHEEL Shape { appearance %s geometry Cylinder { radius 0.04 height 0.025 } } ] }
        Pose { translation 0 -0.115 0.04 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
      ]
    }
  ]
  name "hall"
  controller "way"
  supervisor TRUE
  window "course_panel"
}
''' % (ap('0.04 0.54 0.56'), ap('0.18 0.62 0.36'), ap('0.89 0.34 0.18'), ap('0.13 0.19 0.24'), ap('0.95 0.66 0.23'), ap('0.13 0.19 0.24'))
open(D + 'worlds/labyrinth.wbt', 'w').write(s)
