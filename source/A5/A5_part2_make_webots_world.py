import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, random
from webots_viewpoint import vp

P = ROOT + '/webots_exercises/A5_2_home_in_time/'
r = random.Random(4)
ap = lambda c, q=0.85: f'PBRAppearance {{ baseColor {c} roughness {q} metalness 0 }}'
box = (
    lambda x, y, z, a, b, c, col, rot='0 0 1 0': f'Pose {{ translation {x:.3f} {y:.3f} {z:.3f} rotation {rot} children [ Shape {{ appearance {ap(col)} geometry Box {{ size {a} {b} {c} }} }} ] }}\n'
)
v = '\n  '.join(vp([5.75, -10.4, 4.6], [5.75, 0.1, 0.62], 1.02).split(';'))
import math

al = math.atan(0.32 / 4)
L = math.hypot(4, 0.32)
s = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture A5 part 2: does the courier come home before the battery is empty?"
    "A model world: 1 metre in the picture is 100 metres in reality, 1 second is 1 minute."
  ]
  title "A5 part 2 - Home in time"
  basicTimeStep 20
  coordinateSystem "ENU"
}}
Viewpoint {{
  {v}
}}
Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }}
DirectionalLight {{ ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }}
'''
s += (
    box(8.25, 0.6, -0.03, 8.5, 3.2, 0.06, '0.47 0.60 0.45')
    + box(2, 0.6, 0.16 - 0.03, L, 3.2, 0.06, '0.50 0.64 0.48', f'0 1 0 {al:.5f}')
    + box(-0.5, 0.6, 0.29, 1.0, 3.2, 0.06, '0.47 0.60 0.45')
)
s += (
    box(8.2, 0, 0.004, 8.4, 0.34, 0.01, '0.30 0.36 0.41')
    + box(2, 0, 0.164, L, 0.34, 0.01, '0.30 0.36 0.41', f'0 1 0 {al:.5f}')
    + box(-0.45, 0, 0.324, 0.9, 0.34, 0.01, '0.30 0.36 0.41')
)
z = lambda x: 0.32 if x < 0 else 0.32 * (1 - x / 4) if x < 4 else 0
s += (
    box(-0.35, 0.62, z(-1) + 0.22, 0.6, 0.5, 0.44, '0.04 0.54 0.56')
    + box(-0.35, 0.62, z(-1) + 0.47, 0.72, 0.62, 0.06, '0.13 0.19 0.24')
    + box(-0.35, 0.36, z(-1) + 0.13, 0.2, 0.03, 0.26, '0.95 0.66 0.23')
)
cols = ['0.89 0.80 0.62', '0.75 0.45 0.32', '0.80 0.83 0.86', '0.62 0.67 0.72']
for i in range(1, 13):
    x = i * 1.0
    h = r.uniform(0.35, 0.75)
    c = cols[i % 4]
    s += box(x, 0.72, z(x) + h / 2 - 0.05, 0.52, 0.5, h + 0.1, c) + box(x, 0.72, z(x) + h + 0.02, 0.6, 0.58, 0.05, '0.36 0.26 0.24')
    s += box(x, 0.455, z(x) + 0.12, 0.11, 0.02, 0.24, '0.13 0.19 0.24')
    for k in range(int(h / 0.24)):
        s += box(x - 0.15, 0.462, z(x) + 0.14 + k * 0.22, 0.09, 0.02, 0.1, '0.97 0.93 0.75') + box(
            x + 0.15, 0.462, z(x) + 0.14 + k * 0.22, 0.09, 0.02, 0.1, '0.97 0.93 0.75'
        )
for i in range(12):
    x = i + 0.5
    s += (
        box(x, -0.92, z(x) + 0.08, 0.03, 0.03, 0.16, '0.45 0.33 0.22')
        + f'Pose {{ translation {x} -0.92 {z(x)+.24:.3f} children [ Shape {{ appearance {ap("0.18 0.50 0.30")} geometry Sphere {{ radius {r.uniform(.09,.13):.3f} subdivision 2 }} }} ] }}\n'
    )
w = ''.join(
    f'Pose {{ translation {x} {y} 0.045 rotation 1 0 0 1.5708 children [ Shape {{ appearance {ap("0.13 0.19 0.24")} geometry Cylinder {{ radius 0.045 height 0.03 }} }} ] }}\n'
    for x in (-0.1, 0, 0.1)
    for y in (-0.1, 0.1)
)
s += f'''DEF COURIER Robot {{
  translation 0 0 0.33
  children [
    {w}    Pose {{ translation 0 0 0.13 children [ Shape {{ appearance {ap("0.89 0.34 0.18",.5)} geometry Box {{ size 0.32 0.2 0.14 }} }} ] }}
    Pose {{ translation -0.12 -0.08 0.30 children [ Shape {{ appearance {ap("0.13 0.19 0.24",.5)} geometry Cylinder {{ radius 0.006 height 0.22 }} }} ] }}
    Pose {{ translation -0.12 -0.08 0.42 children [ DEF LAMP Shape {{ appearance PBRAppearance {{ baseColor 0.18 0.62 0.36 roughness 0.5 metalness 0 emissiveColor 0.18 0.62 0.36 }} geometry Sphere {{ radius 0.03 subdivision 2 }} }} ] }}
    Display {{ name "board" width 900 height 210 }}
  ]
  name "courier"
  controller "courier"
  supervisor TRUE
  window "course_panel"
}}
'''
open(P + 'worlds/home_in_time.wbt', 'w').write(s)
