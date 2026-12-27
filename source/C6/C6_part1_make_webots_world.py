import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp
import math


def ap(c, r=0.9, t=0):
    return f'PBRAppearance {{ baseColor {c} roughness {r} metalness 0 transparency {t} }}'


def shp(c, geo, r=0.9, t=0):
    return f'Shape {{ appearance {ap(c,r,t)} geometry {geo} }}'


def box(n, x, y, z, sx, sy, sz, c, extra=''):
    return f'''Solid {{
  translation {x:.3f} {y:.3f} {z:.3f}
  children [ {shp(c,f"Box {{ size {sx:.3f} {sy:.3f} {sz:.3f} }}")} {extra} ]
  name "{n}"
  boundingObject Box {{ size {sx:.3f} {sy:.3f} {sz:.3f} }}
}}
'''


W, H = 6.0, 2.6
WH = 0.30
WALL = '0.80 0.83 0.86'
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C6 part 1: who decides what happens next?"
    "A robot brings something to three hotel rooms. A behaviour tree decides."
  ]
  title "C6 part 1 - Room service"
  basicTimeStep 32
  coordinateSystem "ENU"
}
'''
v = vp([3.0, -5.3, 7.6], [3.0, 3.05, 0], 0.98).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.4 castShadows FALSE }
'''
s += box('floor', 3, 1.6, -0.01, 7.4, 5.2, 0.02, '0.36 0.42 0.47')
s += box('carpet', 3, 1.3, 0.001, 0.001, 0.001, 0.001, '0.5 0.2 0.2')
s += box('block', 3, 1.3, WH / 2, 5.0, 1.6, WH, '0.62 0.67 0.71')
s += (
    box('wall south', 3, -0.55, WH / 2, 7.2, 0.1, WH, WALL)
    + box('wall west', -0.55, 1.3, WH / 2, 0.1, 3.8, WH, WALL)
    + box('wall east', 6.55, 1.3, WH / 2, 0.1, 3.8, WH, WALL)
)
# north wall with three doors of 0.5 m
xs = [-0.6, 1.25, 1.75, 2.75, 3.25, 4.25, 4.75, 6.6]
for i in range(0, 8, 2):
    s += box(f'wall north {i//2}', (xs[i] + xs[i + 1]) / 2, 3.15, WH / 2, xs[i + 1] - xs[i], 0.1, WH, WALL)
for i, x in enumerate((1.5, 3.0, 4.5)):
    r = 201 + i
    s += f'''DEF DOOR{r} Solid {{
  translation {x-.25:.3f} 3.15 0
  children [ Pose {{ translation 0.25 0 {WH/2:.3f} children [ {shp('0.55 0.33 0.17',f"Box {{ size 0.5 0.04 {WH} }}")} ] }} Pose {{ translation 0.42 -0.03 0.15 children [ {shp('0.95 0.66 0.23','Sphere { radius 0.018 }')} ] }} ]
  name "door {r}"
  boundingObject Pose {{ translation 0.25 0 {WH/2:.3f} children [ Box {{ size 0.5 0.04 {WH} }} ] }}
}}
'''
    s += (
        box(f'room {r}', x, 3.62, 0.002, 0.9, 0.8, 0.004, '0.72 0.60 0.45')
        + f'''Pose {{ translation {x} 3.75 0 children [ Pose {{ translation 0 0 0.12 children [ {shp(('0.36 0.32 0.72','0.04 0.54 0.56','0.18 0.62 0.36')[i],'Capsule { radius 0.07 height 0.14 }')} ] }} Pose {{ translation 0 0 0.31 children [ {shp('0.90 0.72 0.58','Sphere { radius 0.06 }')} ] }} ] }}
Pose {{ translation {x-.02} 2.94 0.001 children [ {shp('0.95 0.66 0.23',"Box { size 0.42 0.03 0.003 }")} ] }}
DEF GIFT{r} Pose {{ translation 0 0 -1 children [ {shp('0.89 0.34 0.18','Box { size 0.1 0.1 0.1 }')} ] }}
DEF NOTE{r} Pose {{ translation 0 0 -1 children [ {shp('1 0.92 0.45','Box { size 0.12 0.09 0.008 }')} ] }}
'''
    )
# reception with charger
s += f'''Pose {{ translation 1 -0.38 0 children [ Pose {{ translation 0 0 0.12 children [ {shp('0.18 0.62 0.36','Box { size 0.5 0.16 0.24 }')} ] }} Pose {{ translation 0 0.30 0.001 children [ {shp('0.18 0.62 0.36','Box { size 0.5 0.03 0.003 }')} ] }} ] }}
DEF CART Solid {{
  translation 0 1.35 0
  children [
    Pose {{ translation 0 0 0.14 children [ {shp('0.95 0.66 0.23','Box { size 0.46 0.5 0.22 }')} ] }}
    Pose {{ translation -0.12 0.1 0.31 children [ {shp('0.90 0.92 0.94','Cylinder { radius 0.07 height 0.14 }')} ] }}
    Pose {{ translation 0.12 0.1 0.31 children [ {shp('0.04 0.54 0.56','Cylinder { radius 0.07 height 0.12 }')} ] }}
    Pose {{ translation 0.05 -0.14 0.40 rotation 1 0 0 0.25 children [ {shp('0.55 0.33 0.17','Cylinder { radius 0.012 height 0.55 }')} ] }}
  ]
  name "cleaning cart"
  boundingObject Pose {{ translation 0 0 0.14 children [ Box {{ size 0.46 0.5 0.28 }} ] }}
}}
DEF HOTEL Robot {{
  translation 1 0 0
  rotation 0 0 1 3.14159
  children [
    Pose {{ translation 0 0 0.10 children [ {shp('0.89 0.34 0.18','Cylinder { radius 0.16 height 0.14 }',.5)} ] }}
    Pose {{ translation 0 0 0.24 children [ {shp('0.95 0.95 0.93','Cylinder { radius 0.15 height 0.14 }',.5)} ] }}
    Pose {{ translation 0.13 0 0.26 children [ {shp('0.13 0.19 0.24','Box { size 0.05 0.16 0.07 }',.5)} ] }}
    Pose {{ translation 0 0.15 0.04 rotation 1 0 0 1.5708 children [ DEF WHEEL {shp('0.13 0.19 0.24','Cylinder { radius 0.04 height 0.03 }',.5)} ] }}
    Pose {{ translation 0 -0.15 0.04 rotation 1 0 0 1.5708 children [ USE WHEEL ] }}
    Lidar {{
      translation 0 0 0.17
      name "laser"
      horizontalResolution 180
      fieldOfView 6.28318
      verticalFieldOfView 0.02
      numberOfLayers 1
      near 0.17
      minRange 0.18
      maxRange 8
      noise 0.001
    }}
    Pose {{ translation 0 0 0.335 children [ {shp('0.04 0.54 0.56','Cylinder { radius 0.05 height 0.05 }',.5)} ] }}
    Display {{ name "board" width 900 height 250 }}
  ]
  name "hotel robot"
  controller "hotel"
  supervisor TRUE
  window "course_panel"
}}
'''
if __name__ == '__main__':
    open((ROOT + '/webots_exercises/C6_1_room_service/worlds/room_service.wbt'), 'w').write(s)
