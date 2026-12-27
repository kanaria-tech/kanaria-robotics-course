import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math
from webots_viewpoint import vp

D = ROOT + '/webots_exercises/B1_1_follow_the_path/'
sys.path.insert(0, D + 'controllers/follow')
from track import PATH


def shape(col, geo, tr=0):
    return f'Shape {{ appearance PBRAppearance {{ baseColor {col} roughness 0.9 metalness 0 transparency {tr} }} geometry {geo} }}'


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture B1 part 1: follow a path with pure pursuit."
    "A robot with two driven wheels follows the green line through a hall."
  ]
  title "B1 part 1 - Follow the path"
  basicTimeStep 10
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [
    ContactProperties { material1 "wheel" coulombFriction [ 1.2 ] }
    ContactProperties { material1 "caster" coulombFriction [ 0 ] bounce 0 }
  ]
}
'''
v = vp([1.35, -3.75, 5.3], [1.35, 1.75, 0], 0.80).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.25 0.5 -1 intensity 1.5 castShadows FALSE }
'''
s += '''DEF FLOOR Solid {
  translation 1.3 1.2 -0.02
  children [ %s ]
  boundingObject Box { size 5.6 4.2 0.04 }
}
''' % shape('0.36 0.42 0.47', 'Box { size 5.6 4.2 0.04 }')
# path as thin boxes, slightly above the floor
seg = []
step = 4
P = PATH[::step] + [PATH[-1]]
for (x0, y0), (x1, y1) in zip(P, P[1:]):
    L = math.hypot(x1 - x0, y1 - y0)
    a = math.atan2(y1 - y0, x1 - x0)
    if L > 1e-6:
        seg.append(
            f'Pose {{ translation {(x0+x1)/2:.3f} {(y0+y1)/2:.3f} 0.001 rotation 0 0 1 {a:.4f} children [ Shape {{ appearance GREEN geometry Box {{ size {L+.012:.3f} 0.03 0.002 }} }} ] }}'
        )
seg[0] = seg[0].replace('appearance GREEN', 'appearance DEF GREEN PBRAppearance { baseColor 0.18 0.62 0.36 roughness 1 metalness 0 }')
s += '# the path\n' + '\n'.join(x.replace('appearance GREEN', 'appearance USE GREEN') for x in seg) + '\n'
for x, y, sx, sy in ((1.5, 0.6, 1.9, 0.45), (2.5, 1.9, 1.4, 0.5), (0.6, 1.35, 1.1, 0.4)):
    s += f'''Solid {{ translation {x} {y} 0.12 children [ {shape('0.75 0.45 0.2',f'Box {{ size {sx} {sy} 0.24 }}')} ] name "shelf {x}" }}
'''
s += '''DEF ROBOT Robot {
  translation 0 0 0.04
  children [
    Pose { translation -0.02 0 0.045 children [ %s ] }
    Pose { translation 0.07 0 0.1 children [ %s ] }
    HingeJoint {
      jointParameters HingeJointParameters { axis 0 1 0 anchor 0 0.1 0 }
      device RotationalMotor { name "left wheel" maxVelocity 60 maxTorque 2 }
      endPoint Solid {
        translation 0 0.1 0
        rotation 1 0 0 1.5708
        children [ DEF TYRE %s Pose { translation 0 0 -0.0135 children [ DEF HUB %s ] } ]
        name "left wheel" contactMaterial "wheel"
        boundingObject Cylinder { radius 0.04 height 0.025 subdivision 36 }
        physics Physics { density -1 mass 0.08 }
      }
    }
    HingeJoint {
      jointParameters HingeJointParameters { axis 0 1 0 anchor 0 -0.1 0 }
      device RotationalMotor { name "right wheel" maxVelocity 60 maxTorque 2 }
      endPoint Solid {
        translation 0 -0.1 0
        rotation 1 0 0 1.5708
        children [ USE TYRE Pose { translation 0 0 0.0135 children [ USE HUB ] } ]
        name "right wheel" contactMaterial "wheel"
        boundingObject Cylinder { radius 0.04 height 0.025 subdivision 36 }
        physics Physics { density -1 mass 0.08 }
      }
    }
    Solid {
      translation -0.09 0 -0.025
      children [ %s ]
      name "caster" contactMaterial "caster"
      boundingObject Sphere { radius 0.015 }
      physics Physics { density -1 mass 0.05 }
    }
    Display { name "board" width 860 height 240 }
  ]
  name "path follower"
  boundingObject Pose { translation -0.02 0 0.045 children [ Box { size 0.22 0.16 0.05 } ] }
  physics Physics { density -1 mass 1.2 centerOfMass [ -0.03 0 0.01 ] inertiaMatrix [ 0.004 0.006 0.008 0 0 0 ] }
  controller "follow"
  supervisor TRUE
  window "course_panel"
}
''' % (
    shape('0.04 0.54 0.56', 'Box { size 0.22 0.16 0.05 }'),
    shape('0.95 0.66 0.23', 'Box { size 0.03 0.08 0.03 }'),
    shape('0.13 0.19 0.24', 'Cylinder { radius 0.04 height 0.025 }'),
    shape('0.95 0.66 0.23', 'Box { size 0.05 0.012 0.002 }'),
    shape('0.13 0.19 0.24', 'Sphere { radius 0.015 }'),
)
open(D + 'worlds/follow_the_path.wbt', 'w').write(s)
print(len(seg), 'segments')
