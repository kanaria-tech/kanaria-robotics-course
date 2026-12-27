import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp


def box(name, x, y, z, sx, sy, sz, col, rot='', transp=0, extra='', tex=None, bo=True):
    ap = f'PBRAppearance {{ baseColor {col} roughness 0.9 metalness 0 transparency {transp} }}'
    if tex:
        ap = f'PBRAppearance {{ baseColorMap ImageTexture {{ url [ "textures/{tex}" ] }} roughness 0.9 metalness 0 }}'
    return f'''DEF {name} Solid {{
  translation {x} {y} {z}
  {rot}
  children [
    DEF {name}_SHAPE Shape {{
      appearance {ap}
      geometry Box {{ size {sx} {sy} {sz} }}
    }}
    {extra}
  ]
  name "{name.lower()}"
  boundingObject Box {{ size {sx} {sy} {sz} }}
}}
'''


D = 0.8
st = [0.5 + D * i for i in range(7)]
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture A3 part 1: what does each sensor miss?"
    "A cart with three sensors drives past seven objects."
  ]
  title "A3 part 1 - Blind spots"
  basicTimeStep 16
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
}
'''
v = vp([2.9, -4.7, 2.3], [2.9, 0.75, 0.55], 0.94).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''DEF SKY Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DEF LAMP DirectionalLight { ambientIntensity 0.5 direction 0.25 0.6 -1 intensity 1.5 castShadows FALSE }
'''
s += box('FLOOR', 2.9, 0.6, -0.01, 7.0, 2.6, 0.02, '0.36 0.42 0.47')
s += box('WALL', 2.9, 1.55, 0.45, 7.0, 0.1, 0.9, '0.93 0.94 0.95')
s += box('CRATE', st[0], 1.1, 0.18, 0.3, 0.2, 0.36, '0.75 0.45 0.2')
s += """DEF GLASS Solid {
  translation %g 1.0 0.25
  children [
    # A real laser often passes through clear glass. The simulated laser does not know this,
    # so the pane has a narrow slot at the height of the beam.
    Pose { translation 0 0 -0.146 children [ Shape { appearance DEF GLASS_LOOK PBRAppearance { baseColor 0.75 0.9 0.92 roughness 0.3 metalness 0 transparency 0.8 } geometry Box { size 0.5 0.012 0.208 } } ] }
    Pose { translation 0 0 0.114 children [ Shape { appearance USE GLASS_LOOK geometry Box { size 0.5 0.012 0.272 } } ] }
  ]
  name "glass"
  boundingObject Box { size 0.5 0.012 0.5 }
}
""" % st[1]
s += box('WHITE_BOX', st[2], 1.04, 0.18, 0.36, 0.08, 0.36, '0.93 0.94 0.95')
s += box('BOARD', st[3], 1.05, 0.22, 0.42, 0.02, 0.44, '0.17 0.42 0.62', rot='rotation 0 0 1 0.70')
s += box('POLE', st[4], 1.0, 0.25, 0.012, 0.012, 0.5, '0.15 0.17 0.2')
s += box(
    'TABLE',
    st[5],
    1.15,
    0.36,
    0.5,
    0.34,
    0.03,
    '0.75 0.45 0.2',
    extra='Pose { translation 0.2 0.12 -0.19 children [ Shape { appearance PBRAppearance { baseColor 0.3 0.3 0.33 roughness 0.9 metalness 0 } geometry Box { size 0.03 0.03 0.35 } } ] } Pose { translation -0.2 0.12 -0.19 children [ Shape { appearance PBRAppearance { baseColor 0.3 0.3 0.33 roughness 0.9 metalness 0 } geometry Box { size 0.03 0.03 0.35 } } ] }',
)
s += box('POSTER', st[6], 1.4985, 0.22, 0.34, 0.003, 0.36, '0.75 0.45 0.2')
s += '''DEF CART Robot {
  translation 0 0 0
  children [
    DEF RAIL Pose { translation 2.9 0 0.015 children [ Shape { appearance PBRAppearance { baseColor 0.13 0.19 0.24 roughness 0.5 metalness 0 } geometry Box { size 6.6 0.06 0.03 } } ] }
    SliderJoint {
      jointParameters JointParameters { axis 1 0 0 }
      device [
        LinearMotor { name "drive" maxVelocity 5 maxForce 1000 }
        PositionSensor { name "position" }
      ]
      endPoint Solid {
        translation 0 0 0.12
        children [
          Shape { appearance PBRAppearance { baseColor 0.89 0.34 0.18 roughness 0.5 metalness 0 } geometry Box { size 0.2 0.2 0.14 } }
          Pose { translation 0 0.02 0.1 children [ Shape { appearance PBRAppearance { baseColor 0.13 0.19 0.24 roughness 0.5 metalness 0 } geometry Box { size 0.16 0.1 0.07 } } ] }
          DEF LASER Lidar {
            translation 0 0.08 0.10
            rotation 0 0 1 1.5708
            name "laser"
            horizontalResolution 5
            fieldOfView 0.02
            verticalFieldOfView 0.004
            numberOfLayers 1
            minRange 0.05
            maxRange 4
            noise 0.004
          }
          DEF ULTRASONIC DistanceSensor {
            translation -0.05 0.08 0.10
            rotation 0 0 1 1.5708
            name "ultrasonic"
            lookupTable [ 0 0 0.004, 3 3 0.004 ]
            type "sonar"
            numberOfRays 61
            aperture 0.40
          }
          DEF CAMERA Camera {
            translation 0.05 0.08 0.10
            rotation 0 0 1 1.5708
            name "camera"
            fieldOfView 0.5
            width 160
            height 120
          }
        ]
        name "cart"
        physics Physics { density -1 mass 2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.02 0.02 0.02 0 0 0 ] }
      }
    }
    Display { name "map" width 800 height 200 }
  ]
  name "sensor cart"
  controller "survey"
  supervisor TRUE
  window "course_panel"
}
'''
open((ROOT + '/webots_exercises/A3_1_blind_spots/worlds/blind_spots.wbt'), 'w').write(s)
