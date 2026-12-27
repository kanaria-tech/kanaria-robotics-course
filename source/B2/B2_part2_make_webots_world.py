import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp
import math


def shp(geo, col, r=0.7, tr=0):
    return f'Shape {{ appearance PBRAppearance {{ baseColor {col} roughness {r} metalness 0 transparency {tr} }} geometry {geo} }}'


def pose(x, y, z, ch, rot=''):
    return f'Pose {{ translation {x} {y} {z} {rot} children [ {ch} ] }}\n'


INK = '0.13 0.19 0.24'
TEAL = '0.04 0.54 0.56'
OR = '0.89 0.34 0.18'
VI = '0.36 0.32 0.72'
AM = '0.95 0.66 0.23'
GR = '0.62 0.67 0.71'


# true height of the glass above the plan, metres; x 0 .. 0.80
def glass(x):
    return 0.004 * math.sin(math.pi * (x - 0.02) / 0.42) + 0.0045 * max(0, (x - 0.45) / 0.35)


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture B2 part 2: wipe the glass."
    "A tool wipes a pane that is not exactly where the drawing says."
  ]
  title "B2 part 2 - Wipe the glass"
  basicTimeStep 2
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [
    ContactProperties { material1 "sponge" material2 "glass" coulombFriction [ 0.2 ] bounce 0 softERP 0.2 softCFM 0.002 }
  ]
}
'''
v = vp([0.40, -1.30, 0.50], [0.40, 0, 0.16], 0.90).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.2 0.6 -1 intensity 1.5 castShadows FALSE }
'''
s += pose(0.4, 0.1, -0.16, shp('Box { size 1.5 0.7 0.02 }', '0.36 0.42 0.47', 0.9))
s += 'DEF TABLE Solid { translation 0.4 0 -0.13 children [ %s ] name "table" boundingObject Box { size 1.4 0.3 0.04 } }\n' % shp(
    'Box { size 1.4 0.3 0.04 }', GR, 0.8
)
n = 20
dx = 0.80 / n
seg = ''
bo = ''
for i in range(n):
    x0, x1 = i * dx, (i + 1) * dx
    z0, z1 = glass(x0), glass(x1)
    a = -math.atan2(z1 - z0, dx)
    L = math.hypot(dx, z1 - z0)
    r = f'rotation 0 1 0 {a:.5f}'
    seg += pose(round((x0 + x1) / 2, 4), 0, round((z0 + z1) / 2 - 0.004, 5), shp(f'Box {{ size {L+.0005:.5f} 0.22 0.008 }}', '0.55 0.78 0.82', 0.2, 0.25), r)
    bo += pose(round((x0 + x1) / 2, 4), 0, round((z0 + z1) / 2 - 0.004, 5), f'Box {{ size {L+.0005:.5f} 0.22 0.008 }}', r)
s += f'DEF GLASS Solid {{ children [ {seg} {pose(.02,0,-.06,shp("Box { size 0.03 0.2 0.1 }",INK))} {pose(.78,0,-.055,shp("Box { size 0.03 0.2 0.11 }",INK))} ] name "glass" contactMaterial "glass" boundingObject Group {{ children [ {bo} ] }} }}\n'
s += f'''DEF WIPER Robot {{
  children [
    {pose(.4,.16,.42,shp('Box { size 1.1 0.04 0.05 }',INK,.5))}
    {pose(-.12,.16,.12,shp('Box { size 0.05 0.05 0.58 }',INK,.5))}
    {pose(.92,.16,.12,shp('Box { size 0.05 0.05 0.58 }',INK,.5))}
    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [ LinearMotor {{ name "along" maxVelocity 5 maxForce 5000 }} PositionSensor {{ name "x" }} ]
      endPoint Solid {{
        translation 0 0.06 0.40
        children [
          Shape {{ appearance PBRAppearance {{ baseColor {TEAL} roughness 0.5 metalness 0 }} geometry Box {{ size 0.10 0.16 0.09 }} }}
          SliderJoint {{
            jointParameters JointParameters {{ axis 0 0 1 }}
            device [ LinearMotor {{ name "down" maxVelocity 5 maxForce 2000 }} PositionSensor {{ name "z" }} ]
            endPoint Solid {{
              translation 0 -0.06 -0.355
              children [
                {pose(0,0,.17,shp('Cylinder { radius 0.014 height 0.34 }',GR,.3))}
                {pose(0,0,.02,shp('Cylinder { radius 0.026 height 0.03 }',VI,.6))}
                Shape {{ appearance PBRAppearance {{ baseColor {AM} roughness 0.9 metalness 0 }} geometry Sphere {{ radius 0.02 subdivision 3 }} }}
              ]
              name "tool"
              contactMaterial "sponge"
              boundingObject Sphere {{ radius 0.02 }}
              physics Physics {{ density -1 mass 1 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01 0 0 0 ] }}
            }}
          }}
        ]
        name "carriage"
        physics Physics {{ density -1 mass 20 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.2 0.2 0.2 0 0 0 ] }}
      }}
    }}
    Display {{ name "board" width 900 height 230 }}
  ]
  name "wiper"
  controller "wipe"
  window "course_panel"
  supervisor TRUE
}}
'''
if __name__ == '__main__':
    open((ROOT + '/webots_exercises/B2_2_wipe_the_glass/worlds/wipe_the_glass.wbt'), 'w').write(s)
