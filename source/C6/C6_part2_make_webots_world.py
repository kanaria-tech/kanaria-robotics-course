import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C6_part1_make_webots_world import shp, box, ap, vp

s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C6 part 2: thinking ahead."
    "A kitchen robot makes tea. A planner in 60 lines finds the steps."
  ]
  title "C6 part 2 - Tea time"
  basicTimeStep 32
  coordinateSystem "ENU"
}
'''
v = vp([2.15, -3.75, 5.9], [2.15, 3.25, 0], 0.97).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.4 castShadows FALSE }
'''
s += box('floor', 2.15, 1.8, -0.01, 5.2, 4.0, 0.02, '0.36 0.42 0.47')
for i in range(6):
    for j in range(4):
        if (i + j) % 2:
            s += f"Pose {{ translation {.35+i*.72:.2f} {.75+j*.72:.2f} 0.001 children [ {shp('0.42 0.48 0.53','Box { size 0.72 0.72 0.002 }')} ] }}\n"
s += (
    box('wall north', 2.15, 3.75, 0.3, 5.2, 0.08, 0.6, '0.80 0.83 0.86')
    + box('wall west', -0.42, 1.8, 0.3, 0.08, 4.0, 0.6, '0.80 0.83 0.86')
    + box('wall east', 4.72, 1.8, 0.3, 0.08, 4.0, 0.6, '0.80 0.83 0.86')
)
WOOD = '0.62 0.40 0.22'
s += (
    f'''Pose {{ translation 2.2 0.42 0 children [ Pose {{ translation 0 0 0.34 children [ {shp(WOOD,'Box { size 1.0 0.5 0.04 }')} ] }} '''
    + ' '.join(
        f"Pose {{ translation {x} {y} 0.16 children [ {shp('0.42 0.27 0.15','Box { size 0.05 0.05 0.32 }')} ] }}" for x in (-0.44, 0.44) for y in (-0.19, 0.19)
    )
    + ' ] }\n'
)


def cab(x, y, col, door, sign, depth=0.44, w=0.62, h=0.72):
    # open to the robot's side, no roof: a doll's house. sign +1: opens towards +x
    o = f'''Pose {{ translation {x} {y} 0 children [
  Pose {{ translation 0 0 0.17 children [ {shp(col,f'Box {{ size {depth} {w} 0.34 }}')} ] }}
  Pose {{ translation {-sign*(depth/2-.015)} 0 {h/2} children [ {shp(col,f'Box {{ size 0.03 {w} {h} }}')} ] }}
  Pose {{ translation 0 {w/2-.015} {h/2} children [ {shp(col,f'Box {{ size {depth} 0.03 {h} }}')} ] }}
  Pose {{ translation 0 {-(w/2-.015)} {h/2} children [ {shp(col,f'Box {{ size {depth} 0.03 {h} }}')} ] }}
] }}
DEF {door} Pose {{ translation {x+sign*(depth/2+.012):.3f} {y-w/2:.3f} 0 children [ Pose {{ translation 0 {w/2} {h/2} children [ {shp('0.89 0.91 0.93' if 'FRIDGE' in door else '0.75 0.52 0.30',f'Box {{ size 0.024 {w} {h} }}')} ] }} Pose {{ translation {sign*.03} {w-.08} 0.45 children [ {shp('0.13 0.19 0.24','Box { size 0.03 0.03 0.12 }')} ] }} ] }}
'''
    return o


s += cab(0.08, 0.6, '0.70 0.47 0.26', 'CUPBOARD_DOOR', 1) + cab(4.22, 2.4, '0.84 0.87 0.90', 'FRIDGE_DOOR', -1)
s += f'''Pose {{ translation 0.08 2.0 0 children [ Pose {{ translation 0 0 0.17 children [ {shp('0.84 0.87 0.90','Box { size 0.44 0.8 0.34 }')} ] }} Pose {{ translation 0.02 0.12 0.345 children [ {shp('0.42 0.62 0.72','Box { size 0.28 0.34 0.02 }')} ] }} Pose {{ translation -0.14 0.12 0.45 children [ {shp('0.45 0.50 0.55','Cylinder { radius 0.02 height 0.22 }')} ] }} Pose {{ translation -0.08 0.12 0.56 children [ {shp('0.45 0.50 0.55','Box { size 0.14 0.03 0.03 }')} ] }} ] }}
Pose {{ translation 2.0 3.22 0 children [ Pose {{ translation 0 0 0.17 children [ {shp('0.20 0.26 0.31','Box { size 0.9 0.5 0.34 }')} ] }} Pose {{ translation 0.12 0 0.343 children [ {shp('0.89 0.34 0.18','Cylinder { radius 0.12 height 0.012 }')} ] }} Pose {{ translation -0.2 0 0.343 children [ {shp('0.45 0.50 0.55','Cylinder { radius 0.12 height 0.012 }')} ] }} ] }}
DEF CUP Pose {{ translation 0 0 -2 children [ Pose {{ translation 0 0 0.06 children [ {shp('0.96 0.96 0.94','Cylinder { radius 0.055 height 0.12 }',.5)} ] }} Pose {{ translation 0 -0.065 0.06 children [ {shp('0.96 0.96 0.94','Box { size 0.02 0.05 0.06 }',.5)} ] }} ] }}
DEF TEA Pose {{ translation 0 0 -2 children [ {shp('0.45 0.20 0.05','Cylinder { radius 0.047 height 0.012 }')} ] }}
DEF TEABAG Pose {{ translation 0 0 -2 children [ Pose {{ translation 0 0 0.06 children [ {shp('0.95 0.66 0.23','Box { size 0.02 0.06 0.08 }')} ] }} ] }}
DEF KETTLE Pose {{ translation 0 0 -2 children [ Pose {{ translation 0 0 0.08 children [ {shp('0.04 0.54 0.56','Cylinder { radius 0.09 height 0.16 }',.4)} ] }} Pose {{ translation 0 0 0.18 children [ {shp('0.13 0.19 0.24','Sphere { radius 0.025 }')} ] }} Pose {{ translation 0.11 0 0.12 children [ {shp('0.04 0.54 0.56','Box { size 0.07 0.03 0.03 }')} ] }} ] }}
DEF STEAM Pose {{ translation 0 0 -2 children [ {shp('1 1 1','Sphere { radius 0.05 }',1,.35)} Pose {{ translation 0.03 0 0.08 children [ {shp('1 1 1','Sphere { radius 0.035 }',1,.5)} ] }} ] }}
DEF MILK Pose {{ translation 0 0 -2 children [ Pose {{ translation 0 0 0.09 children [ {shp('0.36 0.45 0.80','Box { size 0.09 0.09 0.18 }')} ] }} ] }}
DEF ROBOT Robot {{
  translation 2.2 0.9 0
  rotation 0 0 1 -1.5708
  children [
    Pose {{ translation 0 0 0.09 children [ {shp('0.13 0.19 0.24','Cylinder { radius 0.17 height 0.14 }',.5)} ] }}
    Pose {{ translation -0.03 0 0.36 children [ {shp('0.94 0.95 0.95','Cylinder { radius 0.10 height 0.42 }',.5)} ] }}
    Pose {{ translation -0.03 0 0.63 children [ {shp('0.94 0.95 0.95','Sphere { radius 0.10 }',.5)} ] }}
    Pose {{ translation 0.055 0 0.65 children [ {shp('0.13 0.19 0.24','Box { size 0.04 0.13 0.05 }',.5)} ] }}
    Pose {{ translation 0.10 0.075 0.47 children [ {shp('0.89 0.34 0.18','Box { size 0.26 0.03 0.03 }',.5)} ] }}
    Pose {{ translation 0.10 -0.075 0.47 children [ {shp('0.89 0.34 0.18','Box { size 0.26 0.03 0.03 }',.5)} ] }}
    Display {{ name "board" width 900 height 250 }}
  ]
  name "kitchen robot"
  controller "kitchen"
  supervisor TRUE
  window "course_panel"
}}
'''
open((ROOT + '/webots_exercises/C6_2_tea_time/worlds/tea_time.wbt'), 'w').write(s)
