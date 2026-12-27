import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp


def solid(name, x, y, z, sx, sy, sz, col):
    return f'''Solid {{
  translation {x} {y} {z}
  children [ Shape {{ appearance PBRAppearance {{ baseColor {col} roughness 0.9 metalness 0 }} geometry Box {{ size {sx} {sy} {sz} }} }} ]
  name "{name}"
  boundingObject Box {{ size {sx} {sy} {sz} }}
}}
'''


def head(title, info, step, v, extra=''):
    return (
        f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "{info[0]}"
    "{info[1]}"
  ]
  title "{title}"
  basicTimeStep {step}
  coordinateSystem "ENU"
}}
Viewpoint {{
  '''
        + '\n  '.join(v.split(';'))
        + '''
}
Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }
'''
    )


WALL = '0.80 0.83 0.86'


def wall(n, a, b, h=0.35, t=0.08, out=(0, 0), ext=True):
    (ax, ay), (bx, by) = a, b
    ho = abs(by - ay) < 1e-6
    L = abs(bx - ax) + abs(by - ay) + (2 * t if ext else 0)
    cx, cy = (ax + bx) / 2 + out[0] * t / 2, (ay + by) / 2 + out[1] * t / 2
    return solid(n, round(cx, 3), round(cy, 3), h / 2, round(L, 3) if ho else t, t if ho else round(L, 3), h, WALL)


ROBOT = '''    Pose { translation 0 0 0.09 children [ Shape { appearance PBRAppearance { baseColor 0.89 0.34 0.18 roughness 0.5 metalness 0 } geometry Box { size 0.28 0.22 0.1 } } ] }
    Pose { translation -0.02 0 0.15 children [ Shape { appearance PBRAppearance { baseColor 0.95 0.95 0.93 roughness 0.6 metalness 0 } geometry Box { size 0.17 0.12 0.02 } } ] }
    Pose { translation 0 0.12 0.05 rotation 1 0 0 1.5708 children [ DEF WHEEL Shape { appearance PBRAppearance { baseColor 0.13 0.19 0.24 roughness 0.5 metalness 0 } geometry Cylinder { radius 0.05 height 0.025 } } ] }
    Pose { translation 0 -0.12 0.05 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
    Lidar {
      translation 0 0 0.19
      children [ Pose { translation 0 0 0 children [ Shape { appearance PBRAppearance { baseColor 0.04 0.54 0.56 roughness 0.5 metalness 0 } geometry Cylinder { radius 0.045 height 0.05 } } ] } ]
      name "laser"
      horizontalResolution 360
      fieldOfView 6.28318
      verticalFieldOfView 0.02
      numberOfLayers 1
      near 0.06
      minRange 0.08
      maxRange 8
      noise 0.001
    }
'''
if __name__ == '__main__':
    s = head(
        'C1 part 1 - The mail robot',
        ("Introduction to Robotics, lecture C1 part 1: how do programs talk?", "A mail robot made of five small programs drives through a corridor."),
        20,
        vp([1.5, -6.5, 8.5], [1.5, 2.0, 0], 0.84),
    )
    s += solid('floor', 2.2, 2.3, -0.01, 6.4, 7.0, 0.02, '0.36 0.42 0.47')
    for i, (a, b, o) in enumerate(
        (
            ((-0.6, -0.8), (5, -0.8), (0, -1)),
            ((5, -0.8), (5, 5.4), (1, 0)),
            ((-0.6, 0.8), (3.4, 0.8), (0, 1)),
            ((3.4, 0.8), (3.4, 5.4), (-1, 0)),
            ((-0.6, -0.8), (-0.6, 0.8), (-1, 0)),
            ((3.4, 5.4), (5, 5.4), (0, 1)),
        )
    ):
        s += wall(f'wall {i}', a, b, out=o, ext=i in (0, 1, 4, 5))
    s += solid('box', 4.2, 4.2, 0.15, 0.8, 0.4, 0.3, '0.75 0.45 0.2')
    s += (
        '''Pose { translation 4.2 3.4 0.002 children [ Shape { appearance PBRAppearance { baseColor 0.18 0.62 0.36 roughness 1 metalness 0 } geometry Box { size 1.4 0.03 0.002 } } ] }
DEF MAIL Robot {
  children [
'''
        + ROBOT
        + '''    Display { name "board" width 600 height 165 }
  ]
  name "mail robot"
  controller "mail"
  supervisor TRUE
  window "course_panel"
}
'''
    )
    open((ROOT + '/webots_exercises/C1_1_mail_robot/worlds/mail_robot.wbt'), 'w').write(s)
    sys.path.insert(0, (ROOT + '/webots_exercises/C1_2_bad_radio/controllers/remote'))
    from corridor import LEFT, RIGHT
    import math

    s = head(
        'C1 part 2 - Bad radio',
        (
            "Introduction to Robotics, lecture C1 part 2: quality of service",
            "The robot is in the corridor, its brain is on a laptop. The radio between them loses packets.",
        ),
        20,
        vp([4.9, -7.2, 7.4], [4.9, 0.75, 0], 1.1),
    )
    s += solid('floor', 4.9, 0, -0.01, 12.4, 4.6, 0.02, '0.36 0.42 0.47')
    n = 0
    for pts, sg in ((LEFT, 1), (RIGHT, -1)):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            a = math.atan2(by - ay, bx - ax)
            L = math.hypot(bx - ax, by - ay) + 0.06
            cx, cy = (ax + bx) / 2 - sg * 0.04 * math.sin(a), (ay + by) / 2 + sg * 0.04 * math.cos(a)
            n += 1
            q = solid(f'wall {n}', round(cx, 4), round(cy, 4), 0.15, round(L, 4), 0.08, 0.3, WALL)
            s += q.replace('  children', f'  rotation 0 0 1 {a:.5f}\n  children', 1)
    s += (
        '''Pose { translation 9.9 -0.9 0.002 children [ Shape { appearance PBRAppearance { baseColor 0.18 0.62 0.36 roughness 1 metalness 0 } geometry Box { size 0.05 1.04 0.002 } } ] }
DEF REMOTE Robot {
  children [
'''
        + ROBOT
        + '''    Pose { translation -0.1 0.07 0.24 children [ Shape { appearance PBRAppearance { baseColor 0.13 0.19 0.24 roughness 0.5 metalness 0 } geometry Cylinder { radius 0.006 height 0.18 } } ] }
    Display { name "board" width 860 height 230 }
  ]
  name "remote robot"
  controller "remote"
  supervisor TRUE
  window "course_panel"
}
'''
    )
    open((ROOT + '/webots_exercises/C1_2_bad_radio/worlds/bad_radio.wbt'), 'w').write(s)
