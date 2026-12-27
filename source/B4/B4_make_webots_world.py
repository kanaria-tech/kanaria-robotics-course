"""Writes the world of the exercise "Through the door".   .venv/bin/python B4/B4_make_webots_world.py

-> webots_exercises/B4_through_the_door/worlds/through_the_door.wbt
Everything is made of boxes, cylinders and joints of our own. Units: metres, kilograms.
x: through the door, y: to the left, z: up. The wall stands at x = 0, the hinge at y = +0.45."""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'webots_exercises/B4_through_the_door/worlds/through_the_door.wbt'

DARK, TEAL, ORANGE, AMBER, GREY = '0.13 0.19 0.24', '0.04 0.54 0.56', '0.89 0.34 0.18', '0.95 0.66 0.23', '0.62 0.67 0.72'


def look(colour, rough=0.6, more=''):
    return f'appearance PBRAppearance {{ baseColor {colour} roughness {rough} metalness 0 {more}}}'


def box(x, y, z, colour, at='0 0 0', more=''):
    return f'Pose {{ translation {at} children [ Shape {{ {look(colour, more=more)} geometry Box {{ size {x} {y} {z} }} }} ] }}'


def tube(radius, height, colour, at='0 0 0', turn='0 0 1 0', sub=32):
    return (f'Pose {{ translation {at} rotation {turn} children [ Shape {{ {look(colour)} geometry Cylinder '
            f'{{ radius {radius} height {height} subdivision {sub} }} }} ] }}')


def wheel(name, x, y):
    side = 1 if y > 0 else -1
    return f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor {x} {y} -0.12 }}
      device [ RotationalMotor {{ name "{name}" maxVelocity 30 maxTorque 20 }} ]
      endPoint Solid {{
        translation {x} {y} -0.12
        rotation 1 0 0 1.5708
        children [
          Shape {{ {look(DARK, 0.8)} geometry Cylinder {{ radius 0.08 height 0.04 subdivision 48 }} }}
          {tube(0.03, 0.004, AMBER, f'0 0 {-side * 0.021:.3f}')}
        ]
        name "{name}"
        contactMaterial "tyre"
        boundingObject Cylinder {{ radius 0.08 height 0.04 subdivision 48 }}
        physics Physics {{ density -1 mass 0.5 }}
      }}
    }}
'''


# the arm: shoulder, elbow and hand turn about vertical axes, so the weight of the arm loads no motor
ARM = f'''            HingeJoint {{
              jointParameters HingeJointParameters {{ axis 0 0 1 position -1.3 }}
              device [ RotationalMotor {{ name "shoulder" maxVelocity 20 maxTorque 200 }} PositionSensor {{ name "shoulder angle" }} ]
              endPoint Solid {{
                rotation 0 0 1 -1.3
                children [
                  {tube(0.05, 0.08, DARK)}
                  {box(0.45, 0.06, 0.05, ORANGE, '0.225 0 0')}
                  HingeJoint {{
                    jointParameters HingeJointParameters {{ axis 0 0 1 anchor 0.45 0 0 position 1.8 }}
                    device [ RotationalMotor {{ name "elbow" maxVelocity 20 maxTorque 200 }} PositionSensor {{ name "elbow angle" }} ]
                    endPoint Solid {{
                      translation 0.45 0 0
                      rotation 0 0 1 1.8
                      children [
                        {tube(0.042, 0.08, DARK)}
                        {box(0.45, 0.045, 0.04, ORANGE, '0.225 0 0')}
                        BallJoint {{
                          jointParameters BallJointParameters {{ anchor 0.45 0 0 dampingConstant 0.02 }}
                          endPoint Solid {{
                            translation 0.45 0 0
                            children [
                              SliderJoint {{
                                jointParameters JointParameters {{ axis 0 0 1 dampingConstant 1 }}
                                device [ LinearMotor {{ name "hook" maxForce 50 }} ]
                                endPoint Solid {{
                                  children [
                                    {tube(0.03, 0.05, TEAL)}
                                    DEF HAND Connector {{ name "hand" type "active" model "grip" autoLock FALSE distanceTolerance 0.05 axisTolerance 3.14 numberOfRotations 0 snap FALSE }}
                                  ]
                                  name "hook"
                                  physics Physics {{ density -1 mass 0.2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0003 0.0003 0.0003 0 0 0 ] }}
                                }}
                              }}
                            ]
                            name "wrist"
                            physics Physics {{ density -1 mass 0.2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0003 0.0003 0.0003 0 0 0 ] }}
                          }}
                        }}
                      ]
                      name "forearm"
                      physics Physics {{ density -1 mass 0.6 centerOfMass [ 0.2 0 0 ] inertiaMatrix [ 0.001 0.011 0.011 0 0 0 ] }}
                    }}
                  }}
                ]
                name "upper arm"
                physics Physics {{ density -1 mass 1.0 centerOfMass [ 0.2 0 0 ] inertiaMatrix [ 0.001 0.018 0.018 0 0 0 ] }}
              }}
            }}'''

ROBOT = f'''DEF ROBOT Robot {{
  translation -0.66 -0.06 0.2
  children [
    {box(0.50, 0.42, 0.16, DARK)}
    {box(0.02, 0.30, 0.05, TEAL, '0.251 0 0.02')}
    {box(0.44, 0.06, 0.03, GREY, '0 0 0.09')}
{wheel('front left', 0.2, 0.23)}{wheel('front right', 0.2, -0.23)}{wheel('back left', -0.2, 0.23)}{wheel('back right', -0.2, -0.23)}    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [ LinearMotor {{ name "body" maxVelocity 1 maxForce 2000 }} PositionSensor {{ name "body position" }} ]
      endPoint DEF BODY Solid {{
        translation 0 0 0.45
        children [
          {box(0.18, 0.26, 0.62, '0.86 0.89 0.92')}
          {box(0.02, 0.16, 0.10, TEAL, '0.091 0 0.2')}
          {tube(0.06, 0.05, DARK, '0 0 0.33')}
          Pose {{ translation 0 0 0.35 children [
{ARM}
          ] }}
        ]
        name "upper body"
        physics Physics {{ density -1 mass 18 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.68 0.62 0.15 0 0 0 ] }}
      }}
    }}
  ]
  name "door robot"
  boundingObject Box {{ size 0.50 0.42 0.16 }}
  physics Physics {{ density -1 mass 18 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.30 0.41 0.64 0 0 0 ] }}
  controller "door"
  supervisor TRUE
  window "course_panel"
}}
'''

# the camera stands on the right side. The wall on this side is drawn only 30 cm high, so that we can look over it
def view(eye, target):
    """Orientation (axis and angle) of a Webots camera that stands at eye and looks at target. Its x axis looks forwards, z up."""
    f = [b - a for a, b in zip(eye, target)]
    n = math.sqrt(sum(k * k for k in f))
    f = [k / n for k in f]
    m = math.hypot(f[0], f[1])
    left = [-f[1] / m, f[0] / m, 0]
    up = [f[1] * left[2] - f[2] * left[1], f[2] * left[0] - f[0] * left[2], f[0] * left[1] - f[1] * left[0]]
    angle = math.acos((f[0] + left[1] + up[2] - 1) / 2)
    k = 2 * math.sin(angle)
    axis = [(left[2] - up[1]) / k, (up[0] - f[2]) / k, (f[1] - left[0]) / k]
    return ' '.join(f'{v:.6f}' for v in axis + [angle])


EYE, TARGET = (0.75, -3.9, 2.35), (0.12, 0.0, 0.72)

WORLD = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture B4: a robot with wheels, an upper body and an arm goes through a door."
  ]
  title "B4 - Through the door"
  basicTimeStep 4
  coordinateSystem "ENU"
  # Webots lets slow bodies fall asleep and sets their speed to zero. Then a robot that has stood still hardly tips. Never sleep:
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [
    DEF GRIP ContactProperties {{ material1 "tyre" material2 "floor" coulombFriction [ 0.8 ] bounce 0 softCFM 0.00001 }}
  ]
}}
Viewpoint {{
  fieldOfView 0.80
  orientation {view(EYE, TARGET)}
  position {EYE[0]} {EYE[1]} {EYE[2]}
}}
Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }}
DirectionalLight {{ ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }}
DEF FLOOR Solid {{
  translation 0.4 0 -0.05
  children [ Shape {{ {look('0.36 0.42 0.47', 0.9)} geometry Box {{ size 4.8 3.2 0.1 }} }} ]
  name "floor"
  contactMaterial "floor"
  boundingObject Box {{ size 4.8 3.2 0.1 }}
}}
DEF WALL Solid {{
  children [
    {box(0.10, 1.10, 2.1, '0.93 0.95 0.96', '0 1.03 1.05')}
    {box(0.10, 1.10, 0.30, '0.93 0.95 0.96', '0 -1.03 0.15')}
    {box(0.12, 0.03, 2.1, GREY, '0 0.475 1.05')}
    {box(0.12, 0.03, 0.32, GREY, '0 -0.475 0.16')}
    HingeJoint {{
      jointParameters DEF HINGE HingeJointParameters {{ axis 0 0 1 anchor 0 0.45 0 }}
      endPoint DEF DOOR Solid {{
        translation 0 0.45 1.0
        children [
          {box(0.04, 0.90, 1.96, '0.55 0.70 0.78', '0 -0.45 0', 'transparency 0.35 ')}
          {tube(0.014, 0.50, AMBER, '-0.06 -0.80 0')}
          {box(0.05, 0.02, 0.02, AMBER, '-0.035 -0.80 0.24')}
          {box(0.05, 0.02, 0.02, AMBER, '-0.035 -0.80 -0.24')}
          Pose {{ translation -0.06 -0.80 0 children [ DEF HANDLE Connector {{ name "handle" type "passive" model "grip" axisTolerance 3.14 numberOfRotations 0 distanceTolerance 0.05 snap FALSE }} ] }}
        ]
        name "door"
        boundingObject Pose {{ translation 0 -0.45 0 children [ Box {{ size 0.04 0.90 1.96 }} ] }}
        physics Physics {{ density -1 mass 30 centerOfMass [ 0 -0.45 0 ] inertiaMatrix [ 11.6 9.6 2.03 0 0 0 ] }}
      }}
    }}
  ]
  name "wall"
  boundingObject Group {{
    children [
      Pose {{ translation 0 1.045 1.05 children [ Box {{ size 0.10 1.13 2.1 }} ] }}
      Pose {{ translation 0 -1.045 1.05 children [ Box {{ size 0.10 1.13 2.1 }} ] }}
    ]
  }}
}}
{ROBOT}# a ruler on the floor beside the robot, from the back wheels to the front wheels. Black and white: the weight points here.
# Orange: the floor pushes here. When orange reaches the end of the green ruler, the robot begins to tip
DEF RULER Pose {{ translation -0.66 -0.39 0.003 children [
  {box(0.40, 0.045, 0.004, '0.18 0.62 0.36')}
  {box(0.012, 0.11, 0.005, '0.18 0.62 0.36', '-0.20 0 0')}
  {box(0.012, 0.11, 0.005, '0.18 0.62 0.36', '0.20 0 0')}
] }}
DEF CENTRE Pose {{ translation -0.66 -0.39 0.007 children [
  {tube(0.042, 0.004, '0.05 0.05 0.05')}
  {tube(0.024, 0.006, '1 1 1')}
] }}
DEF PRESSURE Pose {{ translation -0.66 -0.39 0.012 children [ {tube(0.030, 0.006, ORANGE)} ] }}
'''

if __name__ == '__main__':
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(WORLD)
    print(OUT)
