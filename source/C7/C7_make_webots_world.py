"""Writes the world of the exercise "The full bowl".   .venv/bin/python C7/C7_make_webots_world.py

-> webots_exercises/C7_full_bowl/worlds/full_bowl.wbt
Everything is made of boxes, cylinders and joints of our own. The places of counter, tables, slippery floor and trolley come from
controllers/waiter/cafe_map.py, so that world and program cannot disagree. x: to the right, y: away from the viewer, z: up. Metres, kilograms."""

import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'webots_exercises/C7_full_bowl'
sys.path[:0] = [str(ROOT / 'lib'), str(FOLDER / 'controllers/waiter')]
from cafe_map import COUNTER, GUEST, GUEST_TABLE, DRY_GRIP, SLIPPERY, SLIPPERY_GRIP, START, TABLES, TROLLEY, WIDTH, DEPTH      # noqa: E402
from webots_viewpoint import vp                                                 # noqa: E402

DARK, TEAL, ORANGE, AMBER, GREY, VIOLET, WHITE, WOOD = ('0.13 0.19 0.24', '0.04 0.54 0.56', '0.89 0.34 0.18', '0.95 0.66 0.23', '0.62 0.67 0.72',
                                                        '0.36 0.27 0.76', '0.96 0.96 0.94', '0.72 0.50 0.31')
# the soup as a pendulum: bowl of radius 0.10 m, filled 0.06 m high. First swing of the liquid (Ibrahim 2005): w^2 = 1.841 g / R * tanh(1.841 h / R)
R, DEEP, SOUP_MASS, DAMP = 0.10, 0.06, 0.5, 0.05
W2 = 1.841 * 9.81 / R * math.tanh(1.841 * DEEP / R)
LENGTH = 9.81 / W2
C = 2 * DAMP * SOUP_MASS * LENGTH**2 * math.sqrt(W2)


def look(colour, rough=0.7, more=''):
    return f'appearance PBRAppearance {{ baseColor {colour} roughness {rough} metalness 0 {more}}}'


def box(x, y, z, colour, at='0 0 0', more='', rough=0.7):
    return f'Pose {{ translation {at} children [ Shape {{ {look(colour, rough, more)} geometry Box {{ size {x} {y} {z} }} }} ] }}'


def tube(radius, height, colour, at='0 0 0', more='', geo=''):
    return f'Pose {{ translation {at} children [ Shape {{ {look(colour, 0.6, more)} geometry Cylinder {{ radius {radius} height {height} subdivision 40 {geo}}} }} ] }}'


def wheel(name, y):
    return f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0 {y} 0 }}
      device [ RotationalMotor {{ name "{name}" maxVelocity 60 maxTorque 1.5 }} ]
      endPoint Solid {{
        translation 0 {y} 0
        rotation 1 0 0 1.5708
        children [ {tube(0.08, 0.035, DARK)} {tube(0.03, 0.037, AMBER)} ]
        name "{name}" contactMaterial "tyre"
        boundingObject Cylinder {{ radius 0.08 height 0.035 subdivision 48 }}
        physics Physics {{ density -1 mass 0.4 }}
      }}
    }}
'''


def caster(x):
    return f'''    Solid {{
      translation {x} 0 -0.0545
      children [ Shape {{ {look(DARK)} geometry Sphere {{ radius 0.025 subdivision 3 }} }} ]
      name "caster {x}" contactMaterial "caster"
      boundingObject Sphere {{ radius 0.025 }}
      physics Physics {{ density -1 mass 0.05 }}
    }}
'''


s = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture C7: which movement is the best?"
    "A robot waiter carries a full bowl of soup around a counter. It plans a short piece, drives the first step, and plans again."
  ]
  title "C7 - The full bowl"
  basicTimeStep 10
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [
    ContactProperties {{ material1 "tyre" material2 "default" coulombFriction [ {DRY_GRIP} ] bounce 0 softCFM 0.00001 }}
    DEF SLIPPERY ContactProperties {{ material1 "tyre" material2 "slippery" coulombFriction [ {SLIPPERY_GRIP} ] bounce 0 softCFM 0.00001 }}
    ContactProperties {{ material1 "caster" material2 "default" coulombFriction [ 0 ] bounce 0 }}
    ContactProperties {{ material1 "caster" material2 "slippery" coulombFriction [ 0 ] bounce 0 }}
  ]
}}
'''
v = vp([4.0, -4.1, 8.3], [4.0, 2.75, 0], 0.80).split(';')     # the empty strip above the back wall is for the display
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }
DirectionalLight { ambientIntensity 0.6 direction 0.25 0.5 -1 intensity 1.6 castShadows TRUE }
'''
x0, y0, x1, y1 = SLIPPERY
s += f'''DEF FLOOR Pose {{ translation {WIDTH / 2} {DEPTH / 2} -0.02 children [ Shape {{ {look('0.80 0.78 0.73', 0.9)} geometry Box {{ size {WIDTH} {DEPTH} 0.04 }} }} ] }}
'''
# five pieces of floor side by side. They must not lie on each other: a wheel that touches two floors holds on the better one
for name, (a0, b0, a1, b1), material in (("in front", (0, 0, WIDTH, y0), "default"), ("behind", (0, y1, WIDTH, DEPTH), "default"), ("left", (0, y0, x0, y1), "default"),
                                         ("right", (x1, y0, WIDTH, y1), "default"), ("at the end of the counter", (x0, y0, x1, y1), "slippery")):
    s += f'''Solid {{
  translation {(a0 + a1) / 2:.3f} {(b0 + b1) / 2:.3f} -0.02
  name "floor {name}" contactMaterial "{material}"
  boundingObject Box {{ size {a1 - a0:.3f} {b1 - b0:.3f} 0.04 }}
}}
'''
s += f'''DEF PUDDLE Pose {{ translation {(x0 + x1) / 2} {(y0 + y1) / 2} 0.001 children [ {box(x1 - x0, y1 - y0, 0.001, '0.45 0.68 0.85', more='transparency 0.45 ', rough=0.05)} ] }}
'''
for (cx, cy, sx, sy) in ((WIDTH / 2, -0.05, WIDTH + 0.2, 0.1), (WIDTH / 2, DEPTH + 0.05, WIDTH + 0.2, 0.1), (-0.05, DEPTH / 2, 0.1, DEPTH), (WIDTH + 0.05, DEPTH / 2, 0.1, DEPTH)):
    s += f'Solid {{ translation {cx} {cy} 0.06 children [ {box(sx, sy, 0.12, GREY)} ] name "wall {cx} {cy}" }}\n'
cx0, cy0, cx1, cy1 = COUNTER
s += (f'Solid {{ translation {(cx0 + cx1) / 2} {(cy0 + cy1) / 2} 0 children [ {box(cx1 - cx0, cy1 - cy0, 0.34, WOOD, "0 0 0.17")} '
      f'{box(cx1 - cx0, cy1 - cy0, 0.03, DARK, "0 0 0.355")} ] name "counter" boundingObject Pose {{ translation 0 0 0.18 children [ Box {{ size {cx1 - cx0} {cy1 - cy0} 0.36 }} ] }} }}\n')
for i, (x, y, r) in enumerate(TABLES):                         # only drawn: the program calculates with their circles whether the robot touches them
    guest = (x, y, r) == GUEST_TABLE
    s += (f'Solid {{ translation {x} {y} 0 children [ {tube(r, 0.03, AMBER if guest else WHITE, "0 0 0.36")} {tube(0.05, 0.35, DARK, "0 0 0.175")} {tube(0.22 if r > 0.4 else 0.16, 0.02, DARK, "0 0 0.01")} '
          f'{tube(0.08, 0.01, GREY, f"{0.2 * math.cos(i + 1):.2f} {0.2 * math.sin(i + 1):.2f} 0.38")} ] name "{"table of the guest" if guest else f"table {i + 1}"}" }}\n')
s += f'Pose {{ translation {GUEST[0]} {GUEST[1]} 0.002 children [ {tube(0.15, 0.002, AMBER)} ] }}\n'
s += f'Pose {{ translation {START[0]} {START[1]} 0.002 children [ {tube(0.30, 0.002, "0.55 0.78 0.78")} ] }}\n'
for i in range(80):
    s += f'DEF TRAIL{i} Pose {{ translation 0 0 -5 children [ Shape {{ {look(ORANGE) if i == 0 else "appearance USE LOOKO"} geometry {"DEF SMALL Cylinder { radius 0.025 height 0.004 }" if i == 0 else "USE SMALL"} }} ] }}\n'.replace('appearance PBRAppearance', 'appearance DEF LOOKO PBRAppearance')
for i in range(25):
    s += f'DEF DOT{i} Pose {{ translation 0 0 -5 children [ Shape {{ {look(VIOLET) if i == 0 else "appearance USE LOOKV"} geometry {"DEF LARGE Cylinder { radius 0.035 height 0.004 }" if i == 0 else "USE LARGE"} }} ] }}\n'.replace('appearance PBRAppearance', 'appearance DEF LOOKV PBRAppearance')
s += f'''DEF TROLLEY Solid {{
  translation 0 0 -5
  children [
    {box(0.40, 0.40, 0.03, GREY, '0 0 0.12')}
    {box(0.40, 0.40, 0.03, GREY, '0 0 0.40')}
    {' '.join(box(0.03, 0.03, 0.40, DARK, f'{a * 0.18} {b * 0.18} 0.22') for a in (-1, 1) for b in (-1, 1))}
    {box(0.40, 0.03, 0.03, ORANGE, '0 0.22 0.55')} {box(0.03, 0.03, 0.18, DARK, '0.18 0.21 0.48')} {box(0.03, 0.03, 0.18, DARK, '-0.18 0.21 0.48')}
    {tube(TROLLEY, 0.003, '0.89 0.34 0.18', '0 0 0.003', 'transparency 0.6 ')}
  ]
  name "trolley"
}}
DEF ROBOT Robot {{
  translation {START[0]} {START[1]} 0.08
  children [
    {tube(0.24, 0.12, TEAL, '0 0 0.05')}
    {tube(0.035, 0.40, DARK, '0 0 0.30')}
    {tube(0.17, 0.015, DARK, '0 0 0.50')}
    {box(0.05, 0.10, 0.03, AMBER, '0.215 0 0.10')}
    DEF BOWL Pose {{ translation 0 0 0.55 children [
      Shape {{ {look(WHITE, 0.4)} geometry Cylinder {{ radius 0.125 height 0.085 subdivision 40 top FALSE bottom FALSE }} }}
      Shape {{ {look(WHITE, 0.4)} geometry Cylinder {{ radius 0.122 height 0.085 subdivision 40 top FALSE bottom FALSE }} }}
      {tube(0.123, 0.004, WHITE, '0 0 -0.042')} ] }}
    BallJoint {{
      jointParameters BallJointParameters {{ anchor 0 0 {0.55 + LENGTH:.4f} dampingConstant {C:.6f} }}
      endPoint DEF SOUP Solid {{
        translation 0 0 0.55
        children [ {tube(0.112, 0.006, '0.86 0.30 0.10')} {tube(0.02, 0.0065, '0.98 0.92 0.80', '0.05 0.02 0.0005')} {tube(0.014, 0.0065, '0.25 0.55 0.25', '-0.04 -0.03 0.0005')} ]
        name "soup"
        physics Physics {{ density -1 mass {SOUP_MASS} centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0001 0.0001 0.0001 0 0 0 ] }}
      }}
    }}
{wheel('left wheel', 0.18)}{wheel('right wheel', -0.18)}{caster(0.17)}{caster(-0.17)}
    Display {{ name "board" width 800 height 92 }}
  ]
  name "waiter"
  boundingObject Pose {{ translation 0 0 0.06 children [ Cylinder {{ radius 0.24 height 0.10 }} ] }}
  physics Physics {{ density -1 mass 12 centerOfMass [ 0 0 0.03 ] inertiaMatrix [ 0.22 0.22 0.30 0 0 0 ] }}
  controller "waiter"
  supervisor TRUE
  window "course_panel"
}}
'''
(FOLDER / 'worlds').mkdir(parents=True, exist_ok=True)
(FOLDER / 'worlds/full_bowl.wbt').write_text(s)
print(f'soup: pendulum of {100 * LENGTH:.1f} cm, {math.sqrt(W2) / (2 * math.pi):.2f} swings per second')
