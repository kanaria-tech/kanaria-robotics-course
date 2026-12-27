"""Writes the world of the exercise "Build before you buy".   .venv/bin/python E8/E8_make_webots_world.py

-> webots_exercises/E8_build_before_you_buy/worlds/library.wbt
Everything is made of boxes, cylinders, balls and joints of our own. Units: metres, kilograms.
x: along the corridor, y: to the left, z: up. The robot starts at x = 0. The program changes the sizes of its wheels,
its battery and its books, and it moves the reading table, the tape and the tools for the tests."""

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'webots_exercises/E8_build_before_you_buy/worlds/library.wbt'

DARK, TEAL, ORANGE, AMBER, VIOLET, GREY = '0.13 0.19 0.24', '0.04 0.54 0.56', '0.89 0.34 0.18', '0.95 0.66 0.23', '0.36 0.32 0.72', '0.62 0.67 0.72'
WHITE, WOOD, FLOOR, GREEN = '0.94 0.95 0.96', '0.72 0.53 0.35', '0.62 0.66 0.69', '0.18 0.62 0.36'
FOOT, RAMP, RISE = 3.0, 1.15, 0.10                       # m: the ramp begins here, its length, its height (parts.py has the same numbers)
A = math.asin(RISE / RAMP)
TOP = FOOT + RAMP * math.cos(A)
SIDE = 0.6                                               # m: half of the width of the corridor


def look(colour, rough=0.6, more=''):
    return f'appearance PBRAppearance {{ baseColor {colour} roughness {rough} metalness 0 {more}}}'


def box(x, y, z, colour, at='0 0 0', turn='', rough=0.6, more='', name=''):
    turn = f'rotation {turn} ' if turn else ''
    return (f'Pose {{ translation {at} {turn}children [ Shape {{ {look(colour, rough, more)} geometry {name}Box {{ size {x:.5g} {y:.5g} {z:.5g} }} }} ] }}\n')


def tube(radius, height, colour, at='0 0 0', turn='0 0 1 0', sub=32, name=''):
    return (f'Pose {{ translation {at} rotation {turn} children [ Shape {{ {look(colour)} geometry {name}Cylinder '
            f'{{ radius {radius} height {height} subdivision {sub} }} }} ] }}\n')


def ball(radius, colour, at='0 0 0', name=''):
    return f'Pose {{ translation {at} children [ Shape {{ {look(colour)} geometry {name}Sphere {{ radius {radius} subdivision 4 }} }} ] }}\n'


LYING = '1 0 0 1.5708'


def wheel(side):
    """One wheel on its hinge. The program sets radius, mass and inertia. The motor gets its torque from the program."""
    name, y = ('left', 0.09) if side == 'LEFT' else ('right', -0.09)
    out = 1 if y > 0 else -1
    return f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 }}
      device [ RotationalMotor {{ name "{name}" maxVelocity 300 maxTorque 20 }} PositionSensor {{ name "{name} counter" }} ]
      endPoint DEF {side} Solid {{
        translation 0 {y} 0
        rotation {LYING}
        children [
          Shape {{ {look(DARK, 0.85)} geometry DEF {side}_SHAPE Cylinder {{ radius 0.04 height 0.022 subdivision 48 }} }}
          Pose {{ translation 0 0 {-out * 0.0112} children [ Shape {{ {look(ORANGE)} geometry DEF {side}_RIM Cylinder {{ radius 0.024 height 0.002 }} }} ] }}
          {box(0.034, 0.007, 0.002, WHITE, f'0 0 {-out * 0.0126:.4f}')}        ]
        name "{name} wheel"
        contactMaterial "tyre"
        boundingObject DEF {side}_TYRE Cylinder {{ radius 0.04 height 0.022 subdivision 48 }}
        physics DEF {side}_PHYSICS Physics {{ density -1 mass 0.04 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0002 0.0002 0.0002 0 0 0 ] }}
      }}
    }}
'''


# the robot: two plates, two motors under the lower plate, the battery between the plates, the books on top. Origin: middle of the axle
ROBOT = f'''DEF ROBOT Robot {{
  translation 0 0 0.04
  children [
    {box(0.235, 0.135, 0.004, WHITE, '-0.018 0 0.0155')}    {box(0.235, 0.135, 0.004, WHITE, '-0.018 0 0.0665', name='')}\
{''.join('    ' + tube(0.0035, 0.048, GREY, f'{x} {y} 0.041') for x in (-0.128, 0.092) for y in (-0.06, 0.06))}\
{''.join('    ' + tube(0.0125, 0.052, ORANGE, f'0 {y} 0', LYING) for y in (0.046, -0.046))}\
    DEF BATTERY Pose {{ translation -0.055 0 0.032 children [ Shape {{ {look(AMBER)} geometry DEF BATTERY_BOX Box {{ size 0.07 0.057 0.02 }} }} ] }}
    DEF COMPUTER Pose {{ translation 0.055 0 0.026 children [ Shape {{ {look(VIOLET)} geometry DEF COMPUTER_BOX Box {{ size 0.05 0.03 0.012 }} }} ] }}
    {box(0.006, 0.05, 0.022, TEAL, '0.102 0 0.034')}    {tube(0.008, 0.008, DARK, '0.106 0.013 0.034', '0 1 0 1.5708')}    {tube(0.008, 0.008, DARK, '0.106 -0.013 0.034', '0 1 0 1.5708')}\
    DEF EYE Pose {{ translation 0.085 0 -0.028 children [ {box(0.012, 0.06, 0.008, TEAL).strip()} {box(0.005, 0.016, 0.042, GREY, '0 0 0.022').strip()} ] }}
    DEF POST Pose {{ translation -0.115 0 0.0 children [ Shape {{ {look(GREY)} geometry DEF POST_SHAPE Cylinder {{ radius 0.004 height 0.03 }} }} ] }}
    DEF CASTER Pose {{ translation -0.115 0 -0.0275 children [ {ball(0.0125, GREY).strip()} ] }}
    DEF BOOKS Pose {{ translation -0.02 0 0.0685 children [
      {box(0.19, 0.13, 0.028, '0.20 0.42 0.62', '0 0 0.014')}      {box(0.186, 0.004, 0.022, WHITE, '0 -0.0642 0.014')}\
      {box(0.175, 0.125, 0.030, '0.70 0.24 0.22', '-0.004 0.002 0.0435', '0 0 1 0.09')}      {box(0.171, 0.004, 0.024, WHITE, '-0.0095 -0.0596 0.0435', '0 0 1 0.09')}    ] }}
    DEF FLAG Pose {{ translation 0 0 -5 children [
      {tube(0.002, 0.12, DARK, '-0.12 0.05 0.13')}      {box(0.05, 0.002, 0.034, AMBER, '-0.096 0.05 0.172')}    ] }}
    DistanceSensor {{ translation 0.108 0 0.034 name "distance" type "generic" numberOfRays 1 lookupTable [ 0 0 0, 4 4 0 ] resolution -1 }}
{wheel('LEFT')}{wheel('RIGHT')}  ]
  name "Bookworm"
  boundingObject Group {{ children [
    Pose {{ translation -0.018 0 0.045 children [ Box {{ size 0.235 0.135 0.055 }} ] }}
    DEF CASTER_BALL Pose {{ translation -0.115 0 -0.0275 children [ Sphere {{ radius 0.0125 }} ] }}
  ] }}
  physics DEF BODY Physics {{ density -1 mass 1.8 centerOfMass [ -0.025 0 0.045 ] inertiaMatrix [ 0.004 0.010 0.011 0 0 0 ] }}
  contactMaterial "caster"
  controller "bookworm"
  supervisor TRUE
  window "course_panel"
}}
'''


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


def shelf(x, z, seed):
    """A book shelf at the far wall, 0.9 m wide, with books of our own colours."""
    c = random.Random(seed)
    out = box(0.92, 0.20, 0.03, WOOD, f'{x} {SIDE + 0.135} {z + 0.015}') + box(0.92, 0.02, 1.0, WOOD, f'{x} {SIDE + 0.225} {z + 0.5}')
    out += ''.join(box(0.02, 0.20, 1.0, WOOD, f'{x + s * 0.45} {SIDE + 0.135} {z + 0.5}') for s in (-1, 1))
    for row in range(3):
        base = z + 0.03 + 0.325 * row
        out += box(0.88, 0.20, 0.02, WOOD, f'{x} {SIDE + 0.135} {base + 0.315:.3f}')
        at = x - 0.42
        while at < x + 0.36:
            w, h = c.uniform(0.025, 0.055), c.uniform(0.18, 0.27)
            if c.random() < 0.9:
                colour = c.choice([TEAL, ORANGE, AMBER, VIOLET, '0.20 0.42 0.62', '0.70 0.24 0.22', '0.85 0.86 0.84', '0.32 0.52 0.40'])
                out += box(w - 0.004, 0.13, h, colour, f'{at + w / 2:.4f} {SIDE + 0.11} {base + h / 2:.4f}')
            at += w
    return out


def ground(name, x0, x1, z):
    return (f'DEF {name} Solid {{ translation {(x0 + x1) / 2:.5f} 0 {z - 0.05:.5f} children [ Shape {{ {look(FLOOR, 0.9)} geometry DEF {name}_BOX Box {{ size {x1 - x0:.5f} {2 * SIDE} 0.1 }} }} ] '
            f'name "{name.lower()}" contactMaterial "floor" boundingObject USE {name}_BOX }}\n')


def rail(y, x0, x1, z0, z1, name):
    """The low edge of the corridor: 8 cm high. It follows the ramp in one flat piece that is a little too high at the ramp."""
    h = z1 - z0 + 0.08
    return (f'Solid {{ translation {(x0 + x1) / 2:.4f} {y} {z0 + h / 2:.4f} children [ Shape {{ {look(GREY)} geometry DEF {name} Box {{ size {x1 - x0:.4f} 0.03 {h:.4f} }} }} ] '
            f'name "{name.lower()}" contactMaterial "rail" boundingObject USE {name} }}\n')


EYE, TARGET = (-0.95, -1.25, 0.95), (0.42, 0.12, 0.10)
mx, mz = FOOT + RAMP * math.cos(A) / 2 + 0.05 * math.sin(A), RISE / 2 - 0.05 * math.cos(A)
END = 7.3
WORLD = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture E8: choose the parts of a small robot, and see what it can do before you buy them."
  ]
  title "E8 - Build before you buy"
  basicTimeStep 4
  coordinateSystem "ENU"
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [
    ContactProperties {{ material1 "tyre" material2 "floor" coulombFriction [ 0.9 ] bounce 0 softCFM 0.0001 }}
    ContactProperties {{ material1 "caster" material2 "floor" coulombFriction [ 0.02 ] bounce 0 softCFM 0.0001 }}
    ContactProperties {{ material1 "caster" material2 "rail" coulombFriction [ 0.3 ] bounce 0 }}
    ContactProperties {{ material1 "tyre" material2 "rail" coulombFriction [ 0.3 ] bounce 0 }}
  ]
}}
DEF VIEW Viewpoint {{
  fieldOfView 0.80
  orientation {view(EYE, TARGET)}
  position {EYE[0]} {EYE[1]} {EYE[2]}
  follow "Bookworm"
  followType "Tracking Shot"
}}
Background {{ skyColor [ 0.90 0.93 0.95 ] luminosity 0.6 }}
DirectionalLight {{ ambientIntensity 0.5 direction 0.3 0.6 -1 intensity 1.5 castShadows TRUE }}
{ground('FLOOR', -1.0, FOOT, 0)}{ground('PLATFORM', TOP, END, RISE)}\
DEF RAMP Solid {{ translation {mx:.5f} 0 {mz:.5f} rotation 0 1 0 {-A:.6f} children [ Shape {{ {look('0.52 0.57 0.61', 0.9)} geometry DEF RAMP_BOX Box {{ size {RAMP} {2 * SIDE} 0.1 }} }} ] name "ramp" contactMaterial "floor" boundingObject USE RAMP_BOX }}
'''
for y, side in ((SIDE + 0.015, 'FAR'), (-SIDE - 0.015, 'NEAR')):
    WORLD += rail(y, -1.0, FOOT, 0, 0, side + '_1') + rail(y, FOOT, TOP, 0, RISE, side + '_2') + rail(y, TOP, END, RISE, RISE, side + '_3')
for k, x in enumerate((-0.45, 0.50, 2.35, 5.0, 5.95)):
    WORLD += shelf(x, 0 if x < FOOT else RISE, 10 + k)
# strips of wood across the ramp, only paint
for k in range(6):
    s = 0.10 + 0.19 * k
    WORLD += box(0.03, 1.1, 0.002, '0.70 0.74 0.77', f'{FOOT + s * math.cos(A):.4f} 0 {s * math.sin(A) + 0.0011:.4f}', f'0 1 0 {-A:.6f}')
# the wall behind the ramp, with a poster of the course colours
WORLD += box(1.75, 0.02, 1.0, WHITE, f'{(2.80 + 4.55) / 2} {SIDE + 0.225} 0.55') + box(0.9, 0.02, 1.0, WHITE, f'1.42 {SIDE + 0.225} 0.5')
# the lending desk behind the start
WORLD += (box(0.05, 0.9, 0.42, TEAL, '-0.72 0 0.21') + box(0.34, 0.98, 0.03, WOOD, '-0.84 0 0.435')
          + box(0.18, 0.12, 0.03, '0.20 0.42 0.62', '-0.84 0.25 0.465') + box(0.17, 0.12, 0.03, AMBER, '-0.84 0.24 0.495', '0 0 1 0.2'))
WORLD += box(0.02, 0.5, 0.002, TEAL, '0 0 0.0012')                                 # the start line
WORLD += f'''DEF BOARD Pose {{ translation 1.42 {SIDE + 0.205} 0.60 children [ DEF BOARD_SHAPE Shape {{ {look(WHITE)} geometry Box {{ size 0.86 0.01 0.52 }} }} ] }}
'''
WORLD += f'''DEF TAPE Pose {{ children [
  {box(FOOT + 0.10, 0.02, 0.0016, '0.05 0.05 0.06', f'{(FOOT - 0.10) / 2} 0 0.0014')}
  {box(RAMP, 0.02, 0.0016, '0.05 0.05 0.06', f'{(FOOT + TOP) / 2:.4f} 0 {RISE / 2 + 0.0022:.4f}', f'0 1 0 {-A:.6f}')}
  {box(6.3 - TOP, 0.02, 0.0016, '0.05 0.05 0.06', f'{(6.3 + TOP) / 2:.4f} 0 {RISE + 0.0014:.4f}')}
] }}
DEF GOAL Pose {{ translation 6 0 {RISE} children [ {box(0.03, 0.60, 0.002, GREEN, '0 0 0.0024').strip()} {box(0.20, 0.60, 0.001, '0.66 0.84 0.72', '0 0 0.0008').strip()} ] }}
DEF TABLE Solid {{
  translation 6.5 0 {RISE}
  children [
    {box(0.02, 0.80, 0.50, '0.86 0.89 0.92', '0.01 0 0.25')}    {box(0.46, 0.90, 0.03, WOOD, '0.21 0 0.515')}\
    {box(0.02, 0.80, 0.50, '0.86 0.89 0.92', '0.40 0 0.25')}    {tube(0.05, 0.015, DARK, '0.25 0.28 0.537')}    {tube(0.008, 0.26, DARK, '0.25 0.28 0.66')}    {ball(0.055, AMBER, '0.25 0.28 0.80')}\
    {box(0.20, 0.28, 0.012, WHITE, '0.18 -0.08 0.537', '0 0 1 0.15')}  ]
  name "reading table"
  boundingObject Pose {{ translation 0.01 0 0.25 children [ Box {{ size 0.02 0.80 0.50 }} ] }}
}}
# tools for the tests. They wait below the floor
DEF BLOCK Pose {{ translation 0 0 -5 children [ {box(0.11, 0.07, 0.07, WOOD, '-0.04 0 0.035').strip()} ] }}
DEF RULER Pose {{ translation 0 0 -5 children [
  {box(1.0, 0.03, 0.003, AMBER, '0.5 -0.17 0.0016')}
  {''.join(box(0.004, 0.03, 0.0008, DARK, f'{k / 10} -0.17 0.0035') for k in range(11))}] }}
DEF CARTON Solid {{ translation 0 0 -5 children [ {box(0.14, 0.24, 0.20, WHITE, '0.07 0 0.10').strip()} {box(0.142, 0.05, 0.202, AMBER, '0.07 0 0.10').strip()} ] name "carton" boundingObject Pose {{ translation 0.07 0 0.10 children [ Box {{ size 0.14 0.24 0.20 }} ] }} }}
'''

if __name__ == '__main__':
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(WORLD + ROBOT)
    print(OUT, 'ramp', round(math.degrees(A), 2), 'degrees, top at', round(TOP, 3))
