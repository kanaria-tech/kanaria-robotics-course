"""Writes the world of the exercise B3_find_the_hole.     python3 B3/B3_make_webots_world.py

The block has a round hole of 20.6 mm. For the physics it is built from boxes that stand around the hole, for the eye it is a mesh.
The pin has 20 mm. For the physics it is a bundle of thin capsules on a circle: smooth sides and an edge that is rounded with 1 mm.
Everything in metres. The top of the block is z = 0, the middle of the hole is x = y = 0.
"""
import sys
from math import atan2, cos, pi, sin
from pathlib import Path

R_PIN, R_HOLE, EDGE, DEPTH = 0.010, 0.0103, 0.001, 0.030      # radius of the pin, of the hole, of the rounded edge; depth of the hole
RODS, WALLS = 16, 24                                          # capsules of the pin, boxes around the hole
LONG = 0.050                                                  # length of the free part of the pin
SOFT_ERP, SOFT_CFM, STEP = 0.2, 1e-6, 2
FRICTION = 0.24       # Webots limits friction along x and along y separately, a square instead of a circle. So it is 0.24 along the
                      # axes and on the walls of the hole, 0.34 along the diagonal, and 0.31 on average over all directions of a search.


def view(x, y, z, down, field):
    """A viewpoint that looks to the back (along y) and a little down (degrees)."""
    a = down * pi / 360                                       # half angles: first down about y, then 90 degrees about z
    w, i, j, k = cos(pi / 4) * cos(a), -sin(pi / 4) * sin(a), cos(pi / 4) * sin(a), sin(pi / 4) * cos(a)
    n = (i * i + j * j + k * k) ** 0.5
    return f"fieldOfView {field} position {x} {y} {z} orientation {i / n:.5f} {j / n:.5f} {k / n:.5f} {2 * atan2(n, w):.5f} near 0.01"


VIEW = view(0, -0.30, 0.108, 19, 0.44)


def look(r, g, b, rough=0.6, metal=0, clear=0):
    return f"PBRAppearance {{ baseColor {r} {g} {b} roughness {rough} metalness {metal} transparency {clear} }}"


STEEL, INK, TEAL = look(0.80, 0.84, 0.87, 0.35), look(0.13, 0.19, 0.24, 0.5), look(0.04, 0.54, 0.56, 0.6)
ORANGE, GREY, WOOD = look(0.89, 0.34, 0.18, 0.6), look(0.62, 0.67, 0.71, 0.7), look(0.80, 0.68, 0.50, 0.8)


def shape(geometry, appearance, x=0.0, y=0.0, z=0.0, turn=None):
    r = f" rotation {turn}" if turn else ""
    return f"Pose {{ translation {x:g} {y:g} {z:g}{r} children [ Shape {{ appearance {appearance} geometry {geometry} }} ] }}"


def half_block(part, appearance, half=0.045, n=36):
    """The back half of the block as a mesh; for the eye the front half is cut away. part: "top", "hole" (its wall), "cut" (the faces where the block is cut open) or "sides"."""
    points, faces, now = [], [], ["top"]

    def quad(*q):
        if now[0] != part:
            return
        i = len(points)
        points.extend(q)
        faces.append(f"{i} {i + 1} {i + 2} {i + 3} -1")

    ring = [(R_HOLE * cos(pi * k / n), R_HOLE * sin(pi * k / n)) for k in range(n + 1)]

    def outside(x, y):                                       # the point of the square in the same direction
        m = half / max(abs(x), abs(y))
        return x * m, y * m

    for (x0, y0), (x1, y1) in zip(ring, ring[1:]):
        (a0, b0), (a1, b1) = outside(x0, y0), outside(x1, y1)
        now[0] = "top"
        quad((x0, y0, 0), (a0, b0, 0), (a1, b1, 0), (x1, y1, 0))
        now[0] = "hole"
        quad((x0, y0, 0), (x1, y1, 0), (x1, y1, -DEPTH), (x0, y0, -DEPTH))
        now[0] = "sides"
        if a0 == a1 or b0 == b1:
            quad((a0, b0, 0), (a0, b0, -DEPTH), (a1, b1, -DEPTH), (a1, b1, 0))
        else:                                                                                 # around a corner
            c = (half if a0 > 0 else -half, half)
            now[0] = "top"
            quad((x0, y0, 0), (a0, b0, 0), (*c, 0), (a1, b1, 0))
            now[0] = "sides"
            quad((a0, b0, 0), (a0, b0, -DEPTH), (*c, -DEPTH), (*c, 0))
            quad((*c, 0), (*c, -DEPTH), (a1, b1, -DEPTH), (a1, b1, 0))
    now[0] = "cut"
    for sx in (-1, 1):
        quad((sx * R_HOLE, 0, 0), (sx * half, 0, 0), (sx * half, 0, -DEPTH), (sx * R_HOLE, 0, -DEPTH))
    xyz = ", ".join(f"{x:.5f} {y:.5f} {z:.5f}" for x, y, z in points)
    # both sides of every face, so that the direction of the corners does not matter
    both = faces + [" ".join(reversed(f.split()[:-1])) + " -1" for f in faces]
    return f"Shape {{ appearance {appearance} geometry IndexedFaceSet {{ coord Coordinate {{ point [ {xyz} ] }} coordIndex [ {', '.join(both)} ] creaseAngle 0.3 }} }}"


def block():
    wide, long = 0.045, 0.060
    boxes = []
    for k in range(WALLS):
        a, r = 2 * pi * k / WALLS, R_HOLE + long / 2
        boxes.append(f"Pose {{ translation {r * cos(a):.6f} {r * sin(a):.6f} {-DEPTH / 2 - 0.0025:g} rotation 0 0 1 {a:.6f} "
                     f"children [ Box {{ size {long} {wide} {DEPTH + 0.005:g} }} ] }}")
    boxes.append(f"Pose {{ translation 0 0 {-DEPTH - 0.01:g} children [ Box {{ size 0.2 0.2 0.02 }} ] }}")          # the bottom of the hole
    return f"""DEF BLOCK Solid {{
  children [
    {half_block("top", look(0.42, 0.53, 0.64, 0.8))}
    {half_block("sides", look(0.42, 0.53, 0.64, 0.8))}
    {half_block("hole", look(0.22, 0.31, 0.40, 0.8))}
    {half_block("cut", look(0.66, 0.74, 0.81, 0.8))}
  ]
  name "block"
  contactMaterial "block"
  boundingObject Group {{ children [
    {chr(10).join(boxes)}
  ] }}
}}"""


def pin():
    r = R_PIN - EDGE
    rods = "\n".join(f"Pose {{ translation {r * cos(2 * pi * k / RODS):.6f} {r * sin(2 * pi * k / RODS):.6f} {LONG / 2:g} "
                     f"children [ Capsule {{ radius {EDGE} height {LONG - 2 * EDGE:g} }} ] }}" for k in range(RODS))
    # visual: the pin with a rounded edge (a lathe of three cylinders is enough for the eye)
    eye = [shape(f"Cylinder {{ radius {R_PIN} height {LONG - EDGE:g} subdivision 48 }}", STEEL, z=(LONG + EDGE) / 2),
           shape(f"Cylinder {{ radius {R_PIN - 0.0003:g} height {EDGE * 0.6:g} subdivision 48 }}", STEEL, z=EDGE * 0.75),
           shape(f"Cylinder {{ radius {R_PIN - EDGE:g} height {EDGE:g} subdivision 48 }}", STEEL, z=EDGE / 2)]
    # orange lines on the pin, 10, 20 and 30 mm above the tip
    eye += [shape(f"Cylinder {{ radius {R_PIN + 0.0001:g} height {h:g} subdivision 48 bottom FALSE top FALSE }}", ORANGE, z=z)
            for z, h in ((0.01, 0.0006), (0.02, 0.0006), (0.03, 0.0014))]
    hand = [shape("Box { size 0.012 0.024 0.05 }", INK, x=s * 0.0185, z=0.062) for s in (-1, 1)]
    hand += [shape("Box { size 0.0026 0.022 0.03 }", TEAL, x=s * 0.0112, z=0.055) for s in (-1, 1)]
    hand += [shape("Cylinder { radius 0.01 height 0.03 subdivision 48 }", STEEL, z=0.062)]
    hand += [shape("Box { size 0.06 0.036 0.03 }", INK, z=0.1), shape("Cylinder { radius 0.017 height 0.02 }", ORANGE, z=0.125)]
    return eye, hand, rods


def world():
    eye, hand, rods = pin()
    middle = 0.080                                           # height of the centre of mass above the tip
    return f"""#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture B3: find the hole."
    "A hand puts a pin into a hole. The camera is a few millimetres wrong, and the hand has to feel its way."
  ]
  title "B3 - Find the hole"
  basicTimeStep {STEP}
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [
    DEF CONTACT ContactProperties {{ material1 "pin" material2 "block" coulombFriction [ {FRICTION} ] bounce 0 softERP {SOFT_ERP} softCFM {SOFT_CFM} }}
  ]
}}
Viewpoint {{
  {VIEW}
}}
Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }}
DirectionalLight {{ ambientIntensity 0.6 direction 0.3 0.6 -1 intensity 1.6 castShadows FALSE }}
{shape("Box { size 0.6 0.6 0.02 }", WOOD, z=-DEPTH - 0.0101)}
{block()}
# what the camera reports: the program puts this ring where the camera believes the hole to be
DEF GUESS Pose {{ translation 0 0 -1 children [
  {" ".join(shape("Box { size 0.0014 0.0009 0.0004 }", TEAL, 0.0125 * cos(2 * pi * k / 40), 0.0125 * sin(2 * pi * k / 40), 0.0004, f"0 0 1 {2 * pi * k / 40 + pi / 2:.4f}") for k in range(40))}
] }}
DEF HAND Robot {{
  children [
    SliderJoint {{
      jointParameters JointParameters {{ axis 1 0 0 }}
      device [ LinearMotor {{ name "x" maxVelocity 10 maxForce 2000 }} PositionSensor {{ name "x position" }} ]
      endPoint Solid {{
        name "x slide"
        physics Physics {{ density -1 mass 0.2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.001 0.001 0.001 0 0 0 ] }}
        children [
          SliderJoint {{
            jointParameters JointParameters {{ axis 0 1 0 }}
            device [ LinearMotor {{ name "y" maxVelocity 10 maxForce 2000 }} PositionSensor {{ name "y position" }} ]
            endPoint Solid {{
              name "y slide"
              physics Physics {{ density -1 mass 0.2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.001 0.001 0.001 0 0 0 ] }}
              children [
                SliderJoint {{
                  jointParameters JointParameters {{ axis 0 0 1 }}
                  device [ LinearMotor {{ name "z" maxVelocity 10 maxForce 2000 }} PositionSensor {{ name "z position" }} ]
                  endPoint Solid {{
                    name "arm"
                    physics Physics {{ density -1 mass 3.4 centerOfMass [ 0 0 0.15 ] inertiaMatrix [ 0.02 0.02 0.02 0 0 0 ] }}
                    children [
                      {shape("Cylinder { radius 0.02 height 0.2 }", GREY, z=0.24)}
                      HingeJoint {{
                        jointParameters HingeJointParameters {{ axis 1 0 0 anchor 0 0 0 }}
                        device [ RotationalMotor {{ name "tilt x" maxVelocity 100 maxTorque 500 }} PositionSensor {{ name "tilt x position" }} ]
                        endPoint Solid {{
                          name "wrist"
                          physics Physics {{ density -1 mass 0.2 centerOfMass [ 0 0 {middle:g} ] inertiaMatrix [ 0.001 0.001 0.001 0 0 0 ] }}
                          children [
                            HingeJoint {{
                              jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0 0 0 }}
                              device [ RotationalMotor {{ name "tilt y" maxVelocity 100 maxTorque 500 }} PositionSensor {{ name "tilt y position" }} ]
                              endPoint DEF PIN Solid {{
                                name "pin"
                                contactMaterial "pin"
                                physics Physics {{ density -1 mass 1 centerOfMass [ 0 0 {middle:g} ] inertiaMatrix [ 0.004 0.004 0.002 0 0 0 ] }}
                                children [
                                  {chr(10).join(eye + hand)}
                                ]
                                boundingObject Group {{ children [
                                  {rods}
                                ] }}
                              }}
                            }}
                          ]
                        }}
                      }}
                    ]
                  }}
                }}
              ]
            }}
          }}
        ]
      }}
    }}
  ]
  name "hand"
  controller "find_hole"
  supervisor TRUE
  window "course_panel"
}}
"""


if __name__ == "__main__":
    place = Path(__file__).resolve().parent.parent / "webots_exercises/B3_find_the_hole/worlds/find_the_hole.wbt"
    if len(sys.argv) > 1:
        place = Path(sys.argv[1])
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(world(), encoding="utf-8")
    print(place)
