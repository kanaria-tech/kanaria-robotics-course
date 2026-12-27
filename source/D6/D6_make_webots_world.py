"""Makes the world of the exercise D6_dinner_for_two: a table, a small arm, two bears, plates and bowls. All shapes are our own."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math

from webots_viewpoint import vp

OUT = ROOT + '/webots_exercises/D6_dinner_for_two/worlds/dinner_for_two.wbt'
INK, LIGHT, WOOD, TEAL, ORANGE = '0.13 0.19 0.24', '0.93 0.94 0.95', '0.66 0.45 0.27', '0.04 0.54 0.56', '0.89 0.34 0.18'
VIOLET, AMBER, WHITE, BLUE, CARD = '0.36 0.32 0.72', '0.95 0.66 0.23', '0.97 0.97 0.95', '0.30 0.52 0.74', '0.76 0.60 0.41'


def app(c, r=0.6, glow=None):
    return f'appearance PBRAppearance {{ baseColor {c} roughness {r} metalness 0 ' + (f'emissiveColor {glow} ' if glow else '') + '}'


def at(p, shape, turn=''):
    return f'Pose {{ translation {p[0]:g} {p[1]:g} {p[2]:g} {turn} children [ {shape} ] }}\n'


def box(p, s, c, r=0.6, turn=''):
    return at(p, f'Shape {{ {app(c, r)} geometry Box {{ size {s[0]:g} {s[1]:g} {s[2]:g} }} }}', turn)


def cyl(p, radius, h, c, r=0.6, turn=''):
    return at(p, f'Shape {{ {app(c, r)} geometry Cylinder {{ radius {radius:g} height {h:g} subdivision {48 if radius > 0.05 else 20} }} }}', turn)


def ball(p, radius, c, r=0.8):
    return at(p, f'Shape {{ {app(c, r)} geometry Sphere {{ radius {radius:g} subdivision 3 }} }}')


def lathe(profile, c, r=0.35, n=36):
    """Turns a line of points (radius, height) around the z axis, like a potter."""
    pts = [(q * math.cos(2 * math.pi * k / n), q * math.sin(2 * math.pi * k / n), z) for q, z in profile for k in range(n)]
    faces = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(profile) - 1) for k in range(n)]
    point = ', '.join('%.4f %.4f %.4f' % p for p in pts)
    index = ' '.join('%d %d %d %d -1' % f for f in faces)
    return (f'Shape {{ {app(c, r)} geometry IndexedFaceSet {{ coord Coordinate {{ point [ {point} ] }} '
            f'coordIndex [ {index} ] creaseAngle 0.8 }} }}\n')


# both walk along the outside from the middle of the bottom, over the rim and back to the middle, so the shape is closed
PLATE = [(0.0005, 0), (0.06, 0), (0.075, 0.004), (0.110, 0.017), (0.110, 0.020), (0.076, 0.008), (0.06, 0.005), (0.0005, 0.005)]
BOWL = [(0.0005, 0), (0.030, 0), (0.034, 0.006), (0.055, 0.026), (0.070, 0.070), (0.066, 0.070), (0.050, 0.030), (0.028, 0.008), (0.0005, 0.006)]


def thing(name, shape):
    return f'DEF {name} Pose {{ translation 0 0 -3 children [ {shape} ] }}\n'


def bear(name, x, colour, scarf):
    s = 1 if x < 0 else -1                             # it looks at the table
    body = (ball((0, 0, -0.10), 0.15, colour) + ball((0, 0, 0.12), 0.105, colour) + ball((0.095 * s, 0, 0.10), 0.045, '0.93 0.85 0.74')
            + ball((0.138 * s, 0, 0.112), 0.014, INK, 0.3) + ''.join(ball((0.085 * s, y, 0.155), 0.012, INK, 0.2) for y in (-0.04, 0.04))
            + ''.join(ball((0, y, 0.205), 0.038, colour) for y in (-0.075, 0.075))
            + ''.join(ball((0.10 * s, y, -0.06), 0.05, colour) for y in (-0.12, 0.12))
            + cyl((0, 0, 0.025), 0.095, 0.035, scarf))
    return f'DEF {name} Pose {{ translation {x} -0.05 0 children [ {body}{cyl((0, 0, -0.42), 0.14, 0.60, WOOD)} ] }}\n'


cat = (ball((0, 0, 0.040), 0.040, '0.35 0.37 0.42') + ball((0, -0.022, 0.085), 0.027, '0.35 0.37 0.42')
       + ''.join(at((x, -0.020, 0.112), f'Shape {{ {app("0.35 0.37 0.42")} geometry Cone {{ bottomRadius 0.010 height 0.022 }} }}') for x in (-0.016, 0.016))
       + ''.join(ball((x, -0.047, 0.092), 0.004, AMBER, 0.2) for x in (-0.010, 0.010))
       + cyl((0.045, 0.012, 0.045), 0.007, 0.07, '0.35 0.37 0.42', turn='rotation 0 1 0 0.5'))
hand = (box((0, 0, 0), (0.10, 0.012, 0.10), CARD, 0.9) + ''.join(box((-0.0375 + 0.025 * i, 0, 0.05 + h / 2), (0.019, 0.012, h), CARD, 0.9)
        for i, h in enumerate((0.060, 0.078, 0.072, 0.050))) + box((0.066, 0, 0.012), (0.045, 0.012, 0.020), CARD, 0.9, 'rotation 0 1 0 -0.6')
        + box((0, 0, -0.105), (0.03, 0.012, 0.11), WOOD, 0.9))
star = ''.join(at((0, 0, 0.004 * i), f'Shape {{ {app(ORANGE if i % 2 else AMBER, 0.5, "0.9 0.45 0.1")} geometry Box {{ size 0.13 0.035 0.012 }} }}',
                  f'rotation 0 0 1 {math.pi * i / 5:.4f}') for i in range(5))
tray = (box((0, -0.10, 0.005), (0.56, 0.38, 0.010), BLUE, 0.5) + ''.join(box((x, -0.10, 0.010), (0.010, 0.38, 0.020), INK, 0.5) for x in (-0.28, 0.28)))
mats = ''.join(box((x, -0.05, 0.0008), (0.24, 0.34, 0.0016), c, 0.9) for x, c in ((-0.42, '0.62 0.82 0.78'), (0.42, '0.96 0.83 0.60')))
camera = (cyl((0.32, 0.45, 0.10), 0.012, 1.62, INK, 0.5) + box((0.21, 0.45, 0.90), (0.24, 0.02, 0.02), INK, 0.5)
          + box((0.10, 0.45, 0.87), (0.06, 0.06, 0.04), TEAL, 0.4) + cyl((0.10, 0.45, 0.845), 0.014, 0.012, '0.1 0.1 0.12', 0.2))
legs = ''.join(box((x, y, -0.38), (0.05, 0.05, 0.68), WOOD) for x in (-0.54, 0.54) for y in (-0.29, 0.29))

world = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture D6: AI that writes robot programs, and how to check them before a robot runs them."
    "A small arm sets the table for two bears. Twelve finished programs want to do it. Not all of them are good."
  ]
  title "D6 - Dinner for two"
  basicTimeStep 16
  coordinateSystem "ENU"
}}
Viewpoint {{
  {chr(10).join(vp((0.0, -1.95, 1.30), (0.0, 0.0, 0.40), 0.84).split(";"))}
}}
Background {{ skyColor [ 0.86 0.90 0.93 ] luminosity 0.6 }}
DirectionalLight {{ ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }}
{box((0, 0, -0.735), (4, 4, 0.02), '0.47 0.53 0.58', 0.9)}{box((0, 0, -0.02), (1.20, 0.70, 0.04), WOOD, 0.7)}{legs}{tray}{mats}{camera}
{bear('BEAR_1', -0.80, '0.58 0.39 0.24', TEAL)}{bear('BEAR_2', 0.80, '0.78 0.62 0.42', VIOLET)}
{thing('PLATE_1', lathe(PLATE, WHITE))}{thing('PLATE_2', lathe(PLATE, WHITE))}{thing('BOWL_1', lathe(BOWL, TEAL))}{thing('BOWL_2', lathe(BOWL, ORANGE))}
{thing('TOY_CAT', cat)}{thing('HAND', hand)}{thing('STAR', star)}
DEF ARM Robot {{
  translation 0 0.25 0
  rotation 0 0 1 -1.5707963
  children [
    {cyl((0, 0, 0.23), 0.050, 0.46, INK, 0.5)}{cyl((0, 0, 0.006), 0.085, 0.012, INK, 0.5)}
    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 0 1 }}
      device [ RotationalMotor {{ name "shoulder" maxVelocity 60 maxTorque 1000 controlPID 50 0 0 }} PositionSensor {{ name "q1" }} ]
      endPoint Solid {{
        translation 0 0 0.49
        children [
          {box((0.18, 0, 0), (0.36, 0.062, 0.05), LIGHT, 0.4)}{cyl((0, 0, 0), 0.046, 0.062, TEAL, 0.4)}{cyl((0.36, 0, 0), 0.036, 0.054, TEAL, 0.4)}
          HingeJoint {{
            jointParameters HingeJointParameters {{ axis 0 0 1 anchor 0.36 0 0 }}
            device [ RotationalMotor {{ name "elbow" maxVelocity 60 maxTorque 1000 controlPID 50 0 0 }} PositionSensor {{ name "q2" }} ]
            endPoint Solid {{
              translation 0.36 0 0.050
              children [
                {box((0.18, 0, 0), (0.36, 0.050, 0.04), LIGHT, 0.4)}{cyl((0, 0, 0), 0.036, 0.046, TEAL, 0.4)}{cyl((0.36, 0, 0), 0.032, 0.090, INK, 0.4)}
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "lift" maxVelocity 5 maxForce 1000 controlPID 50 0 0 }} PositionSensor {{ name "q3" }} ]
                  endPoint Solid {{
                    translation 0.36 0 -0.54
                    children [
                      {cyl((0, 0, 0.31), 0.011, 0.58, '0.62 0.67 0.71', 0.3)}{cyl((0, 0, 0.012), 0.020, 0.024, ORANGE, 0.5)}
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
    Display {{ name "board" width 960 height 290 }}
  ]
  name "arm"
  controller "waiter"
  supervisor TRUE
  window "course_panel"
}}
'''
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(world)
print('saved', OUT, len(world) // 1000, 'kB')
