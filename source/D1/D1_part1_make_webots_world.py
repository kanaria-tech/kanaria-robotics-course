import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math
from webots_viewpoint import vp

ap = lambda c, r=0.8, m=0, n='': f'appearance {n}PBRAppearance {{ baseColor {c} roughness {r} metalness {m} }}'
bx = lambda c, a, b, d, **k: f'Shape {{ {ap(c,**k)} geometry Box {{ size {a} {b} {d} }} }}'
cy = lambda c, r, h, **k: f'Shape {{ {ap(c,**k)} geometry Cylinder {{ radius {r} height {h} subdivision 40 }} }}'
sp = lambda c, r, **k: f'Shape {{ {ap(c,**k)} geometry Sphere {{ radius {r} subdivision 4 }} }}'
P = lambda x, y, z, ch, rot='': f'Pose {{ translation {x} {y} {z} {rot} children [ {ch} ] }}'
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture D1 part 1: which points belong together?"
    "A depth camera looks at a table. The program finds the things, a suction arm clears the table."
  ]
  title "D1 part 1 - Clear the table"
  basicTimeStep 16
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
}
'''
v = vp([0.40, -1.55, 1.02], [0.13, 0.04, 0.13], 0.84).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.4 castShadows FALSE }
'''
s += f'Solid {{ translation 0 0 -0.015 children [ {bx("0.62 0.55 0.46",.84,.52,.03)} ] name "table" }}\n'
for sx in (-1, 1):
    for sy in (-1, 1):
        s += P(sx * 0.38, sy * 0.22, -0.19, bx("0.45 0.38 0.30", 0.04, 0.04, 0.32)) + '\n'
s += P(0.1, 0, -0.36, bx("0.36 0.42 0.47", 2.4, 1.6, 0.02)) + '\n'
# box for the cleared objects
s += (
    P(
        0.66,
        0,
        -0.20,
        ' '.join(
            [P(0, 0, -0.13, bx("0.13 0.19 0.24", 0.30, 0.44, 0.02))]
            + [P(sg * 0.15, 0, -0.02, bx("0.22 0.30 0.36", 0.012, 0.44, 0.22)) for sg in (-1, 1)]
            + [P(0, sg * 0.22, -0.02, bx("0.22 0.30 0.36", 0.30, 0.012, 0.22)) for sg in (-1, 1)]
        ),
    )
    + '\n'
)
O = [
    ('CARTON', (-0.26, 0.08, 0.075), 0, bx("0.30 0.55 0.75", 0.07, 0.07, 0.15)),
    (
        'CAN',
        (-0.02, 0.13, 0.05),
        0,
        cy(
            "0.80 0.25 0.20",
            0.035,
            0.10,
        ),
    ),
    ('BALL', (0.25, 0.10, 0.035), 0, sp("0.95 0.66 0.23", 0.035)),
    ('SUGAR', (-0.17, -0.10, 0.025), 0.45, bx("0.88 0.86 0.80", 0.10, 0.06, 0.05)),
    ('CUBE_A', (0.05, -0.06, 0.03), 0, bx("0.18 0.55 0.36", 0.06, 0.06, 0.06)),
    ('CUBE_B', (0.122, -0.06, 0.03), 0, bx("0.36 0.32 0.72", 0.06, 0.06, 0.06)),
    ('CARD', (0.27, -0.13, 0.002), 0, bx("0.90 0.35 0.18", 0.085, 0.055, 0.004)),
]
for n, p, a, ch in O:
    s += f'DEF {n} Solid {{ translation {p[0]} {p[1]} {p[2]} rotation 0 0 1 {a} children [ {ch} ] name "{n.lower()}" }}\n'
cam = (0, -0.52, 0.56)
T = math.radians(47)
# camera: x forward, z up.  forward = (0,cos T,-sin T).  rotation = Rz(90) Ry(T)
from scipy.spatial.transform import Rotation as R

rv = (R.from_euler('z', 90, degrees=True) * R.from_euler('y', T)).as_rotvec()
an = math.sqrt(sum(rv**2))
ax = rv / an
dev = f'''      Pose {{
        translation {cam[0]} {cam[1]} {cam[2]}
        rotation {ax[0]:.6f} {ax[1]:.6f} {ax[2]:.6f} {an:.6f}
        children [
          {P(-.03,0,0,bx("0.13 0.19 0.24",.05,.12,.04))}
          {P(-.002,.035,0,cy("0.04 0.54 0.56",.012,.012),'rotation 0 1 0 1.5708')}
          {P(-.002,-.035,0,cy("0.36 0.32 0.72",.012,.012),'rotation 0 1 0 1.5708')}
          RangeFinder {{ name "depth" fieldOfView 0.95 width 160 height 120 minRange 0.05 maxRange 3 }}
        ]
      }}
'''
s += f'''DEF ARM Robot {{
  children [
{dev}    {P(-.55,-.62,.13,bx("0.13 0.19 0.24",.04,.04,1.0))}
    {P(-.27,-.62,.61,bx("0.13 0.19 0.24",.60,.03,.03))}
    {P(0,-.58,.60,bx("0.13 0.19 0.24",.03,.10,.03))}
    {P(-.55,.36,.10,bx("0.13 0.19 0.24",.04,.04,.94))}
    {P(.90,.36,.10,bx("0.13 0.19 0.24",.04,.04,.94))}
    {P(.175,.36,.56,bx("0.13 0.19 0.24",1.5,.05,.05))}
    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [ LinearMotor {{ name "x" maxVelocity 3 acceleration 6 maxForce 5000 }} PositionSensor {{ name "x position" }} ]
      endPoint Solid {{
        translation 0 0 0.60
        children [
          {P(0,.02,.0,bx("0.36 0.42 0.47",.07,.86,.03))}
          SliderJoint {{
            jointParameters JointParameters {{ axis 0 1 0 }}
            device [ LinearMotor {{ name "y" maxVelocity 3 acceleration 6 maxForce 5000 }} PositionSensor {{ name "y position" }} ]
            endPoint Solid {{
              translation 0 0 0
              children [
                {P(0,0,.0,bx("0.89 0.34 0.18",.09,.09,.06))}
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "z" maxVelocity 3 acceleration 8 maxForce 5000 }} PositionSensor {{ name "z position" }} ]
                  endPoint Solid {{
                    translation 0 0 -0.6
                    children [
                      {P(0,0,.36,cy("0.72 0.77 0.81",.009,.68))}
                      {P(0,0,.008,cy("0.04 0.54 0.56",.013,.016))}
                    ]
                    name "tip"
                    physics Physics {{ density -1 mass 0.3 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.001 0.001 0.001, 0 0 0 ] }}
                  }}
                }}
              ]
              name "carriage"
              physics Physics {{ density -1 mass 1 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
            }}
          }}
        ]
        name "bridge"
        physics Physics {{ density -1 mass 2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.01 0.01 0.01, 0 0 0 ] }}
      }}
    }}
    Display {{ name "board" width 1040 height 250 }}
  ]
  name "table robot"
  controller "find"
  supervisor TRUE
  window "course_panel"
}}
'''
open((ROOT + '/webots_exercises/D1_1_clear_the_table/worlds/clear_the_table.wbt'), 'w').write(s)
