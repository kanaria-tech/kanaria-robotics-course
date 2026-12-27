import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp

B = ROOT + '/webots_exercises/C2_1_your_simulator/'


def ap(c, r=0.6):
    return f'appearance PBRAppearance {{ baseColor {c} roughness {r} metalness 0 }}'


TEAL, DARK, GREY, AMB, VIO, ORG = '0.04 0.54 0.56', '0.13 0.19 0.24', '0.62 0.68 0.74', '0.95 0.66 0.23', '0.36 0.32 0.72', '0.89 0.34 0.18'


def world(n):
    s = (
        f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [ "Introduction to Robotics, lecture C2 part 1: build a robot, step {n} of 6" ]
  title "C2 part 1 - Build a robot, step {n}"
  basicTimeStep 16
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
}}
Viewpoint {{
  '''
        + '\n  '.join((vp([0.95, -0.95, 0.68], [0.02, 0.0, 0.10], 0.72) if n < 6 else vp([0.35, -2.1, 1.15], [0.85, 0, 0.08], 0.86)).split(';'))
        + '''
}
Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }
DirectionalLight { ambientIntensity 0.5 direction -0.4 0.6 -1 intensity 1.6 castShadows FALSE }
'''
    )
    s += '''DEF FLOOR Solid {
  translation 0 0 -0.05
  children [ DEF FLOOR_SHAPE Shape { appearance PBRAppearance { baseColor 0.62 0.67 0.71 roughness 0.9 metalness 0 } geometry Box { size 6 6 0.1 } } ]
  name "floor"
  boundingObject USE FLOOR_SHAPE
}
'''
    if n == 6:
        s += '''DEF WALL Solid {
  translation 1.6 0 0.2
  children [ DEF WALL_SHAPE Shape { appearance PBRAppearance { baseColor 0.5 0.24 0.17 roughness 0.9 metalness 0 } geometry Box { size 0.1 1.6 0.4 } } ]
  name "wall"
  boundingObject USE WALL_SHAPE
}
'''
    wh = lambda side, y: f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0.08 {y} -0.03 }}
      device [ RotationalMotor {{ name "{side} motor" maxVelocity 12 maxTorque 1 }} PositionSensor {{ name "{side} encoder" }} ]
      endPoint Solid {{
        translation 0.08 {y} -0.03
        rotation 1 0 0 1.5708
        children [ DEF {side.upper()}_TYRE Shape {{ {ap(DARK)} geometry Cylinder {{ radius 0.055 height 0.03 }} }} Pose {{ translation 0.03 0 0 children [ Shape {{ {ap(AMB)} geometry Cylinder {{ radius 0.01 height 0.032 }} }} ] }} ]
        name "{side} wheel"
        boundingObject USE {side.upper()}_TYRE
        physics Physics {{ density -1 mass 0.15 }}
      }}
    }}
'''
    s += '''DEF CART Robot {
  translation 0 0 0.085
  children [
    # step 1: the body, a box with a colour
    DEF BODY Shape { appearance PBRAppearance { baseColor 0.04 0.54 0.56 roughness 0.6 metalness 0 } geometry Box { size 0.34 0.24 0.07 } }
'''
    if n >= 2:
        s += f'''    # step 2: a battery and a computer. They are only drawn. Their weight is in the mass of the body, below
    Pose {{ translation -0.07 0 0.055 children [ Shape {{ {ap(AMB)} geometry Box {{ size 0.12 0.09 0.04 }} }} ] }}
    Pose {{ translation 0.06 0 0.047 children [ Shape {{ {ap(VIO)} geometry Box {{ size 0.1 0.1 0.024 }} }} ] }}
'''
    if n >= 3:
        s += '    # step 3: two wheels that can turn, and a smooth ball at the back\n' + wh('left', 0.14) + wh('right', -0.14) + f'''    Solid {{
      translation -0.13 0 -0.06
      children [ DEF BALL Shape {{ {ap(GREY)} geometry Sphere {{ radius 0.025 subdivision 3 }} }} ]
      name "ball"
      contactMaterial "smooth"
      boundingObject USE BALL
      physics Physics {{ density -1 mass 0.05 }}
    }}
'''
    if n >= 4:
        s += f'''    # step 4: a distance sensor
    DistanceSensor {{
      translation 0.18 0 0.02
      children [ Shape {{ {ap(ORG)} geometry Box {{ size 0.02 0.06 0.028 }} }} ]
      name "eye"
      lookupTable [ 0 0 0, 2 2 0.01 ]
      type "sonar"
      numberOfRays 3
      aperture 0.2
    }}
'''
    s += '''  ]
  name "cart"
'''
    if n >= 2:
        s += '''  boundingObject USE BODY
  physics Physics { density -1 mass 2.5 centerOfMass [ -0.01 0 0 ] }
'''
    s += f'''  controller "{'first_drive' if n>=5 else '<none>'}"
}}
# the referee: a robot without a body. Its program watch.py knows the exact places, measures, and opens the control panel
Robot {{
  name "referee"
  controller "watch"
  supervisor TRUE
  window "course_panel"
}}
'''
    if n >= 3:
        s = s.replace(
            '  coordinateSystem "ENU"\n',
            '  coordinateSystem "ENU"\n  contactProperties [ ContactProperties { material2 "smooth" coulombFriction [ 0 ] bounce 0 } ContactProperties { coulombFriction [ 1 ] bounce 0 } ]\n',
        )
    return s


for n in range(1, 7):
    open(B + f'worlds/step_{n}.wbt', 'w').write(world(n))
open(B + 'controllers/first_drive/first_drive.py', 'w').write('''"""Step 5: the first program. Drive forwards. Stop the wheels when the eye sees 30 cm or less."""
from controller import Robot

robot = Robot()
STEP = int(robot.getBasicTimeStep())
eye = robot.getDevice("eye")
eye.enable(STEP)
motors = [robot.getDevice("left motor"), robot.getDevice("right motor")]
for motor in motors:
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

while robot.step(STEP) != -1:
    speed = 6.0 if eye.getValue() > 0.30 else 0.0      # rad/s
    for motor in motors:
        motor.setVelocity(speed)
''')
