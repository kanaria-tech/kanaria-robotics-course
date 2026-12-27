"""Makes the world of the exercise E6_who_said_drive: a small care home, a cart with tea, round tables and test figures.
    python3 E6/E6_make_webots_world.py"""
import math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
D = ROOT + '/webots_exercises/E6_who_said_drive/'
sys.path[:0] = [ROOT + '/lib', D + 'controllers/tea_cart']
from webots_viewpoint import vp
from track import PATH, ROOM, THINGS

OUT = D + 'worlds/who_said_drive.wbt'


def look(col, rough=0.9):
    return f'appearance PBRAppearance {{ baseColor {col} roughness {rough} metalness 0 }}'


def shape(col, geo, rough=0.9):
    return f'Shape {{ {look(col, rough)} geometry {geo} }}'


def at(x, y, z, inner, turn=''):
    return f'Pose {{ translation {x:g} {y:g} {z:g} {turn}children [ {inner} ] }}'


x0, x1, y0, y1 = ROOM
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture E6: who may move this robot?"
    "A cart brings tea through a care home. Its commands come by radio, and some of them are not meant for it."
  ]
  title "E6 - Who said drive?"
  basicTimeStep 10
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [
    ContactProperties { material1 "wheel" coulombFriction [ 1.2 ] }
    ContactProperties { material1 "caster" coulombFriction [ 0 ] bounce 0 }
  ]
}
'''
s += 'Viewpoint {\n  ' + '\n  '.join(vp([2.0, -4.9, 7.6], [2.0, 2.45, 0], 0.80).split(';')) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.25 0.5 -1 intensity 1.5 castShadows FALSE }
'''
w, h, cx, cy = x1 - x0, y1 - y0, (x0 + x1) / 2, (y0 + y1) / 2
s += f'''DEF FLOOR Solid {{
  translation {cx:g} {cy:g} -0.02
  children [ {shape('0.80 0.78 0.72', f'Box {{ size {w:g} {h:g} 0.04 }}')} ]
  name "floor"
  boundingObject Box {{ size {w:g} {h:g} 0.04 }}
}}
'''
for name, x, y, a, b in (('wall left', x0 - .03, cy, .06, h + .12), ('wall right', x1 + .03, cy, .06, h + .12), ('wall front', cx, y0 - .03, w, .06), ('wall back', cx, y1 + .03, w, .06)):
    s += f'Solid {{ translation {x:g} {y:g} 0.09 children [ {shape("0.93 0.94 0.95", f"Box {{ size {a:g} {b:g} 0.18 }}")} ] name "{name}" boundingObject Box {{ size {a:g} {b:g} 0.18 }} }}\n'
# the green line as thin boxes, slightly above the floor
P, first = PATH[::4] + [PATH[-1]], True
s += '# the green line\n'
for (ax, ay), (bx, by) in zip(P, P[1:]):
    L = math.hypot(bx - ax, by - ay)
    if L < 1e-6:
        continue
    ap = 'appearance DEF GREEN PBRAppearance { baseColor 0.18 0.62 0.36 roughness 1 metalness 0 }' if first else 'appearance USE GREEN'
    first = False
    s += f'Pose {{ translation {(ax + bx) / 2:.3f} {(ay + by) / 2:.3f} 0.001 rotation 0 0 1 {math.atan2(by - ay, bx - ax):.4f} children [ Shape {{ {ap} geometry Box {{ size {L + .012:.3f} 0.03 0.002 }} }} ] }}\n'
s += at(PATH[-1][0], PATH[-1][1], 0.0015, shape('0.18 0.62 0.36', 'Cylinder { radius 0.14 height 0.002 }')) + '\n'
for k, (x, y, r, kind) in enumerate(THINGS):
    if kind == 'table':
        look_ = at(0, 0, 0.23, shape('0.62 0.44 0.30', f'Cylinder {{ radius {r} height 0.02 subdivision 36 }}', 0.6)) + ' ' + at(0, 0, 0.11, shape('0.75 0.62 0.50', f'Cylinder {{ radius {r * 0.92:g} height 0.22 subdivision 36 }}'))
        look_ += ' ' + at(0.06, 0.02, 0.265, shape('0.96 0.96 0.95', 'Cylinder { radius 0.03 height 0.05 }', 0.4))
    else:
        look_ = at(0, 0, 0.13, shape('0.95 0.66 0.23', f'Cone {{ bottomRadius {r} height 0.52 subdivision 36 }}', 0.6)) + ' ' + at(0, 0, 0.40, shape('0.95 0.66 0.23', 'Sphere { radius 0.075 subdivision 3 }', 0.6))
    hgt = 0.24 if kind == 'table' else 0.4
    s += f'Solid {{ translation {x} {y} 0 children [ {look_} ] name "{kind} {k}" boundingObject Pose {{ translation 0 0 {hgt / 2:g} children [ Cylinder {{ radius {r} height {hgt} subdivision 36 }} ] }} }}\n'
teal, amber, dark = '0.04 0.54 0.56', '0.95 0.66 0.23', '0.13 0.19 0.24'
angles = (85, 50, 22, 0, -22, -50, -85)
eyes = '\n    '.join(f'DistanceSensor {{ translation 0.09 0 0.03 rotation 0 0 1 {math.radians(a):.4f} name "eye {k}" type "generic" numberOfRays 1 lookupTable [ 0 0 0, 0.6 0.6 0 ] }}' for k, a in enumerate(angles))
tray = at(-0.02, 0, 0.115, shape('0.96 0.96 0.95', 'Box { size 0.2 0.15 0.01 }', 0.5)) + '\n    ' + '\n    '.join(at(x, y, 0.145, shape(c, 'Cylinder { radius 0.024 height 0.05 }', 0.4)) for x, y, c in ((-0.07, 0.035, '0.89 0.34 0.18'), (-0.07, -0.035, teal), (0.0, 0.0, '0.36 0.32 0.72')))
wheel = lambda side, sgn: f'''HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0 {sgn * 0.1:g} 0 }}
      device RotationalMotor {{ name "{side} wheel" maxVelocity 60 maxTorque 2 }}
      endPoint Solid {{
        translation 0 {sgn * 0.1:g} 0
        rotation 1 0 0 1.5708
        children [ {shape(dark, 'Cylinder { radius 0.04 height 0.025 }')} {at(0, 0, -sgn * 0.0135, shape(amber, 'Box { size 0.05 0.012 0.002 }'))} ]
        name "{side} wheel" contactMaterial "wheel"
        boundingObject Cylinder {{ radius 0.04 height 0.025 subdivision 36 }}
        physics Physics {{ density -1 mass 0.08 }}
      }}
    }}'''
s += f'''DEF CART Robot {{
  translation 0 0 0.04
  children [
    {at(-0.02, 0, 0.045, shape(teal, 'Box { size 0.22 0.16 0.05 }'))}
    {at(-0.02, 0, 0.09, shape(dark, 'Box { size 0.16 0.11 0.04 }'))}
    {at(0.085, 0, 0.06, shape(amber, 'Box { size 0.012 0.1 0.03 }'))}
    {tray}
    {wheel('left', 1)}
    {wheel('right', -1)}
    Solid {{
      translation -0.09 0 -0.025
      children [ {shape(dark, 'Sphere { radius 0.015 }')} ]
      name "caster" contactMaterial "caster"
      boundingObject Sphere {{ radius 0.015 }}
      physics Physics {{ density -1 mass 0.05 }}
    }}
    {eyes}
    Display {{ name "board" width 860 height 240 }}
  ]
  name "tea cart"
  boundingObject Pose {{ translation -0.02 0 0.045 children [ Box {{ size 0.22 0.16 0.05 }} ] }}
  physics Physics {{ density -1 mass 1.2 centerOfMass [ -0.03 0 0.01 ] inertiaMatrix [ 0.004 0.006 0.008 0 0 0 ] }}
  controller "tea_cart"
  supervisor TRUE
  window "course_panel"
}}
'''
open(OUT, 'w', encoding='utf-8').write(s)
print(OUT, len(s))
