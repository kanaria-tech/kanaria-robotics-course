import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp

P = 'PBRAppearance {{ baseColor {} roughness {} metalness 0 }}'


def shp(geo, col, r=0.7, use=''):
    return f'Shape {{ appearance {P.format(col,r)} geometry {geo} }}'


def pose(x, y, z, ch, rot=''):
    return f'Pose {{ translation {x} {y} {z} {rot} children [ {ch} ] }}\n'


INK = '0.13 0.19 0.24'
TEAL = '0.04 0.54 0.56'
OR = '0.89 0.34 0.18'
VI = '0.36 0.32 0.72'
AM = '0.95 0.66 0.23'
GR = '0.62 0.67 0.71'
WH = '0.93 0.94 0.95'
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture B2 part 1: around the post."
    "A SCARA arm brings six parts from one tray to another. A post stands in the way."
  ]
  title "B2 part 1 - Around the post"
  basicTimeStep 16
  coordinateSystem "ENU"
}
'''
v = vp([1.46, -0.92, 1.36], [0.17, 0.0, 0.33], 0.95).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction -0.5 0.45 -1 intensity 1.5 castShadows FALSE }
'''
s += pose(0.2, 0, -0.01, shp('Box { size 1.1 1.3 0.02 }', '0.36 0.42 0.47', 0.9))
import math

for a, c in ((-50, AM), (50, TEAL)):
    x, y = 0.42 * math.cos(math.radians(a)), 0.42 * math.sin(math.radians(a))
    r = f'rotation 0 0 1 {math.radians(a):.4f}'
    s += pose(round(x, 4), round(y, 4), 0.006, shp('Box { size 0.15 0.21 0.012 }', c if a > 0 else GR, 0.8), r)
s += '''DEF POST Solid {
  translation 0.4 0 0.24
  children [
    %s
    Pose { translation 0 0 0.16 children [ %s ] }
  ]
  name "post"
}
''' % (shp('Cylinder { radius 0.0245 height 0.48 }', OR, 0.6), shp('Cylinder { radius 0.025 height 0.05 }', WH, 0.6))
for i in range(6):
    s += f'DEF PART{i+1} Solid {{ translation 0 0 -1 children [ {shp("Box { size 0.04 0.04 0.04 }",AM,.6)} ] name "part {i+1}" }}\n'
# The cup ends 0.263 m below the hand. With the hand lowered by 0.1 m that is 0.415 - 0.1 - 0.263 = 0.052 m: the top of a part (0.032 + 0.02)
Q1, Q2 = 1.93713, -1.41078   # radians: the arm waits here (elbow to the left), free of the post
s += f'''DEF SCARA Robot {{
  children [
    {pose(0,0,.17,shp('Cylinder { radius 0.055 height 0.34 }',INK,.5))}
    HingeJoint {{
      jointParameters HingeJointParameters {{ position {Q1} axis 0 0 1 }}
      device [ RotationalMotor {{ name "shoulder" maxVelocity 20 maxTorque 1000 }} PositionSensor {{ name "q1" }} ]
      endPoint Solid {{
        translation 0 0 0.37 rotation 0 0 1 {Q1}
        children [
          {pose(.15,0,0,shp('Box { size 0.30 0.06 0.05 }',WH,.4))}
          {pose(0,0,0,shp('Cylinder { radius 0.045 height 0.06 }',TEAL,.4))}
          {pose(.30,0,0.0,shp('Cylinder { radius 0.032 height 0.052 }',TEAL,.4))}
          HingeJoint {{
            jointParameters HingeJointParameters {{ position {Q2} axis 0 0 1 anchor 0.3 0 0 }}
            device [ RotationalMotor {{ name "elbow" maxVelocity 20 maxTorque 1000 }} PositionSensor {{ name "q2" }} ]
            endPoint Solid {{
              translation 0.3 0 0.045 rotation 0 0 1 {Q2}
              children [
                {pose(.125,0,0,shp('Box { size 0.25 0.05 0.04 }',WH,.4))}
                {pose(0,0,0,shp('Cylinder { radius 0.032 height 0.045 }',TEAL,.4))}
                {pose(.25,0,0,shp('Cylinder { radius 0.028 height 0.09 }',INK,.4))}
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "lift" maxVelocity 5 maxForce 1000 }} PositionSensor {{ name "z" }} ]
                  endPoint Solid {{
                    translation 0.25 0 0
                    children [
                      {pose(0,0,-.0815,shp('Cylinder { radius 0.009 height 0.323 }',GR,.3))}
                      {pose(0,0,-.253,shp('Cylinder { radius 0.014 height 0.02 }',VI,.6))}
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
    Display {{ name "map" width 760 height 300 }}
  ]
  name "scara"
  controller "pick"
  window "course_panel"
  supervisor TRUE
}}
'''
open((ROOT + '/webots_exercises/B2_1_around_the_post/worlds/around_the_post.wbt'), 'w').write(s)
