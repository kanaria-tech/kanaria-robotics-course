import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re

sys.argv = ['x']
src = open((ROOT + '/D3/D3_part1_make_webots_world.py')).read()
exec(src[: src.index("cake = ")])
B = ROOT + '/webots_exercises/D3_2_honest_test/'


def block(n, c, s=0.044):
    return f'DEF {n} Solid {{ translation 0 0 -1 children [ Shape {{ {app(c,.7)} geometry Box {{ size {s} {s} {s} }} }} ] name "{n.lower()}" }}\n'


arm = cyl((0, 0, 0.17), 0.055, 0.34, INK, 0.5)
hand = cyl((0, 0, -0.06), 0.009, 0.26, '0.62 0.67 0.71', 0.3) + cyl((0, 0, -0.205), 0.012, 0.03, INK) + sph((0, 0, -0.222), 0.011, OR, 0.5)
col = 'baseColor'
w = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture D3 part 2: three networks for sale."
    "Three networks press the block that you name. Which one would you buy?"
  ]
  title "D3 part 2 - Three networks for sale"
  basicTimeStep 20
  coordinateSystem "ENU"
}}
Viewpoint {{
  VIEW
}}
DEF SKY Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }}
DEF LAMP DirectionalLight {{ ambientIntensity 0.5 direction -0.3 0.3 -1 intensity 1.4 castShadows FALSE }}
{box((.25,0,-.02),(1.1,1.1,.04),'0.62 0.64 0.66',.8).strip()}
{box((.36,0,.001),(.33,.46,.002),'0.90 0.90 0.88',.8).strip()}
{block('RED','0.86 0.16 0.12').strip()}
{block('BLUE','0.12 0.35 0.80').strip()}
{block('ORANGE','0.95 0.50 0.10').strip()}
{block('GREEN','0.15 0.55 0.28').strip()}
DEF SPOT Pose {{ translation 0 0 -1 children [ {cyl((0,0,0),.03,.002,'0.95 0.66 0.23').strip()} ] }}
{box((.36,-.40,.33),(.025,.025,.66),INK).strip()}
{box((.36,-.20,.655),(.025,.42,.02),INK).strip()}
DEF ARM Robot {{
  children [
    {arm}
    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 0 1 }}
      device [ RotationalMotor {{ name "shoulder" maxVelocity 60 maxTorque 1000 controlPID 50 0 0 }} PositionSensor {{ name "q1" }} ]
      endPoint Solid {{
        translation 0 0 0.37
        children [
          {box((.15,0,0),(.30,.06,.05),LG,.4)}{cyl((0,0,0),.045,.06,TEAL,.4)}{cyl((.3,0,0),.032,.052,TEAL,.4)}
          HingeJoint {{
            jointParameters HingeJointParameters {{ axis 0 0 1 anchor 0.3 0 0 }}
            device [ RotationalMotor {{ name "elbow" maxVelocity 60 maxTorque 1000 controlPID 50 0 0 }} PositionSensor {{ name "q2" }} ]
            endPoint Solid {{
              translation 0.3 0 0.045
              children [
                {box((.125,0,0),(.25,.05,.04),LG,.4)}{cyl((0,0,0),.034,.045,TEAL,.4)}{cyl((.25,0,0),.028,.09,INK,.4)}
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "lift" maxVelocity 5 maxForce 1000 controlPID 50 0 0 }} PositionSensor {{ name "z" }} ]
                  endPoint Solid {{
                    translation 0.25 0 0
                    children [
                      {hand}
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
    DEF EYE Pose {{
      translation 0.36 0 0.63
      children [
        {cyl((0,0,.01),.022,.02,INK).strip()}
        Camera {{ rotation 0 1 0 1.5708 name "eye" fieldOfView 0.80 width 32 height 24 near 0.05 }}
      ]
    }}
    Display {{ name "board" width 760 height 330 }}
  ]
  name "arm"
  controller "buyer"
  supervisor TRUE
  window "course_panel"
}}
'''
from webots_viewpoint import vp

w = w.replace('VIEW', '\n  '.join(vp((1.10, -0.66, 0.98), (0.17, -0.18, 0.14), 0.80).split(';')))
open(B + 'worlds/honest_test.wbt', 'w').write(w)
