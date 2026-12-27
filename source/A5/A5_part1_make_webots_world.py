import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp

P = ROOT + '/webots_exercises/A5_1_tall_load/'
ap = lambda c, r=0.8: f'PBRAppearance {{ baseColor {c} roughness {r} metalness 0 }}'
v = '\n  '.join(vp([1.45, -3.7, 1.05], [1.45, 0, 0.60], 0.95).split(';'))
wheel = lambda n, x, y: f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor {x} {y} -0.04 }}
      device [ RotationalMotor {{ name "{n}" maxVelocity 100 maxTorque 60 }} ]
      endPoint DEF {n.upper().replace(' ', '_')} Solid {{
        translation {x} {y} -0.04
        rotation 1 0 0 1.5708
        children [ Shape {{ appearance {ap("0.13 0.19 0.24")} geometry Cylinder {{ radius 0.06 height 0.03 subdivision 48 }} }} Pose {{ translation 0 0 {.016 if y<0 else -.016} rotation 0 0 0 0 children [ Shape {{ appearance {ap("0.95 0.66 0.23")} geometry Cylinder {{ radius 0.025 height 0.004 }} }} ] }} ]
        name "{n}"
        contactMaterial "tyre"
        boundingObject Cylinder {{ radius 0.06 height 0.03 subdivision 48 }}
        physics Physics {{ density -1 mass 0.5 }}
      }}
    }}
'''
marks = '\n'.join(f'    Pose {{ translation {k / 2} 0 0.001 children [ USE MARK ] }}' for k in range(2, 17))  # every 0.5 m, the first one is below
s = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture A5 part 1: a robot with a tall load has to brake."
  ]
  title "A5 part 1 - Tall load"
  basicTimeStep 8
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [
    ContactProperties {{ material1 "tyre" material2 "track" coulombFriction [ 1.4 ] bounce 0 softCFM 0.00001 }}
  ]
}}
Viewpoint {{
  {v}
}}
Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }}
DirectionalLight {{ ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }}
DEF TRACK Solid {{
  children [
    Pose {{ translation 3.8 0 -0.01 children [ Shape {{ appearance {ap("0.36 0.42 0.47",.9)} geometry Box {{ size 9.2 1.2 0.02 }} }} ] }}
    DEF LINE Pose {{ translation 1.5 0 0.001 children [ Shape {{ appearance {ap("0.18 0.62 0.36",.9)} geometry Box {{ size 0.02 1.2 0.002 }} }} ] }}
    Pose {{ translation 0.5 0 0.001 children [ DEF MARK Shape {{ appearance {ap("0.8 0.83 0.86",.9)} geometry Box {{ size 0.008 1.2 0.002 }} }} ] }}
{marks}
  ]
  name "track"
  contactMaterial "track"
  boundingObject Pose {{ translation 3.8 0 -0.01 children [ Box {{ size 9.2 1.2 0.02 }} ] }}
}}
DEF ROBOT Robot {{
  translation 0 0 0.10
  children [
    Shape {{ appearance {ap("0.04 0.54 0.56",.5)} geometry Box {{ size 0.40 0.26 0.09 }} }}
    Pose {{ translation 0.19 0 0.0 children [ Shape {{ appearance {ap("0.95 0.66 0.23",.5)} geometry Box {{ size 0.03 0.10 0.03 }} }} ] }}
    Pose {{ translation 0 0.10 0.62 children [ Shape {{ appearance DEF MASTLOOK {ap("0.62 0.67 0.72",.5)} geometry Box {{ size 0.03 0.03 1.16 }} }} ] }}
    Pose {{ translation 0 -0.10 0.62 children [ Shape {{ appearance USE MASTLOOK geometry Box {{ size 0.03 0.03 1.16 }} }} ] }}
{wheel("front left",.15,.16)}{wheel("front right",.15,-.16)}{wheel("back left",-.15,.16)}{wheel("back right",-.15,-.16)}    SliderJoint {{
      jointParameters JointParameters {{ axis 0 0 1 }}
      device [ LinearMotor {{ name "lift" maxVelocity 3 maxForce 5000 }} PositionSensor {{ name "lift position" }} ]
      endPoint DEF CARRIAGE Solid {{
        children [
          Pose {{ children [ Shape {{ appearance {ap("0.13 0.19 0.24",.5)} geometry Box {{ size 0.08 0.24 0.02 }} }} ] }}
          SliderJoint {{
            jointParameters JointParameters {{ axis 1 0 0 }}
            device [ LinearMotor {{ name "shift" maxVelocity 3 maxForce 5000 }} ]
            endPoint DEF LOAD Solid {{
              children [ Shape {{ appearance {ap("0.89 0.34 0.18",.6)} geometry Box {{ size 0.18 0.16 0.16 }} }} ]
              name "load"
              boundingObject Box {{ size 0.18 0.16 0.16 }}
              physics DEF LOAD_PHYSICS Physics {{ density -1 mass 5 }}
            }}
          }}
        ]
        name "carriage"
        physics Physics {{ density -1 mass 0.05 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.001 0.001 0.001 0 0 0 ] }}
      }}
    }}
    Display {{ name "board" width 760 height 200 }}
  ]
  name "tray robot"
  boundingObject Box {{ size 0.40 0.26 0.09 }}
  physics Physics {{ density -1 mass 10 centerOfMass [ 0 0 0 ] }}
  controller "brake"
  supervisor TRUE
  window "course_panel"
}}
'''
open(P + 'worlds/tall_load.wbt', 'w').write(s)
