"""Makes the world of the exercise C8: the museum of C4 at night, with two violet towers that show the belief of the robot.
    python C8/C8_make_webots_world.py     ->  webots_exercises/C8_left_or_right/worlds/left_or_right.wbt"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # noqa: E402,F401
from C4_part1_make_webots_world import AMB, DARK, GRN, O, ORA, TEAL, VIO, bx, cap, cy, sh, solid, sp, spot  # noqa: E402  the building and its exhibits
from webots_viewpoint import vp  # noqa: E402

W = (0.93, 0.94, 0.95)
STONE = (0.80, 0.76, 0.66)          # the statue is violet in C4; here violet is the belief
RED = (0.85, 0.20, 0.14)


def glass(c, geometry, p, a=0.5, glow=0.6):
    e = ' '.join(f'{glow * v:.3g}' for v in c)
    return (f'Pose {{ translation {p[0]:.4g} {p[1]:.4g} {p[2]:.4g} children [ Shape {{ appearance PBRAppearance {{ baseColor {c[0]} {c[1]} {c[2]} '
            f'transparency {a} roughness 1 metalness 0 emissiveColor {e} }} geometry {geometry} castShadows FALSE }} ] }}')


extra = [
    # the workshop in the west wing: a green mat with a work bench; the east wing: a red light barrier in both doors
    solid('workshop', 1.30, 3.0, [glass(GRN, bx(1.0, 0.7, 0.012), (0, 0, 0.007), 0.15, 0.35)]),
    solid('bench of the workshop', 0.42, 2.55, [sh(bx(0.45, 0.9, 0.05), (0.62, 0.45, 0.28), (0, 0, 0.42))]
          + [sh(bx(0.05, 0.05, 0.40), DARK, (a, b, 0.20)) for a in (-0.18, 0.18) for b in (-0.4, 0.4)]
          + [sh(bx(0.16, 0.10, 0.10), RED, (0.02, 0.2, 0.495)), sh(cy(0.03, 0.18), TEAL, (0.05, -0.2, 0.535))]),
] + [solid(f'light barrier {n}', 5.6, y, [glass(RED, bx(0.015, 1.4, 0.015), (0, 0, z), 0.25, 1.0) for z in (0.12, 0.30, 0.48)])
     for n, y in (('north', 4.9), ('south', 1.1))]
towers = [
    'DEF %s Solid { translation 4 %.4g 0.02 name "belief %s" children [ %s ] }' % (
        h.upper() + '_BELIEF', y, h, glass(VIO, bx(1.5, 0.42, 0.75), (0, 0, 0.375), 0.08, 0.45)) for h, y in (('north', 3.45), ('south', 2.55))]
guard = 'DEF PERSON Solid { translation 4 3 -3 name "guard" children [ %s ] }' % ' '.join(
    [cap((0, 0, 0.10), (0, 0, 0.42), 0.15, (0.16, 0.24, 0.36)), sh(sp(0.10), (0.85, 0.65, 0.52), (0, 0, 0.68)), sh(cy(0.115, 0.05), DARK, (0, 0, 0.76))])
alarm = 'DEF ALARM PointLight { location 6.8 3 1.6 color 1 0.1 0.05 intensity 0 attenuation 0 0 0.25 castShadows FALSE }'
robot = '''DEF GUARD Robot {
  translation 4 4.75 0
  rotation 0 0 1 -1.5708
  name "guard robot"
  controller "left_or_right"
  supervisor TRUE
  window "course_panel"
  children [
    %s
    DEF BOX Pose { translation -0.02 0 0.235 children [ %s ] }
    DEF LOOK Pose { translation 0 0 -5 children [ %s ] }
  ]
}''' % (
    '\n    '.join([
        sh(cy(0.16, 0.10), DARK, (0, 0, 0.08)), sh(cy(0.15, 0.03), (0.86, 0.88, 0.90), (0, 0, 0.145)),
        sh(cy(0.035, 0.06), ORA, (0, 0.17, 0.035), (1, 0, 0, 1.5708)), sh(cy(0.035, 0.06), ORA, (0, -0.17, 0.035), (1, 0, 0, 1.5708)),
        sh(bx(0.03, 0.10, 0.06), TEAL, (0.145, 0, 0.18), e=(0.1, 0.5, 0.5))]),
    sh(bx(0.17, 0.17, 0.15), AMB) + ' ' + sh(bx(0.175, 0.03, 0.155), W),
    'Pose { translation 0.42 0 0.30 rotation 0 1 0 -1.5708 children [ Shape { appearance PBRAppearance { baseColor 0.05 0.75 0.78 transparency 0.62 '
    'roughness 1 metalness 0 emissiveColor 0.03 0.45 0.47 } geometry Cone { bottomRadius 0.22 height 0.60 subdivision 24 } castShadows FALSE } ] }')
v = vp((4.0, -3.4, 11.4), (4.0, 3.05, 0), 0.80)
world = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture C8: how sure is sure enough?"
    "A guard robot stands in one of two halls that look the same. When may it go?"
  ]
  title "C8 - Left or right?"
  basicTimeStep 40
  coordinateSystem "ENU"
}}
Viewpoint {{
  {v.replace(';', chr(10) + '  ')}
}}
Background {{ skyColor [ 0.075 0.105 0.135 ] luminosity 0.5 }}
DirectionalLight {{ ambientIntensity 0.7 direction 0.35 0.5 -1 intensity 1.3 color 0.86 0.92 1 castShadows TRUE }}
{chr(10).join(spot(x, y, i) for x, y, i in ((4, 0.35, 3.2), (4.2, 5.6, 3.4), (1.3, 3.0, 2.0)))}
{alarm}
{chr(10).join(o.replace('0.36 0.32 0.72', '%g %g %g' % STONE) if 'statue' in o else o for o in O)}
{chr(10).join(extra)}
{chr(10).join(towers)}
{guard}
{robot}
'''
if __name__ == '__main__':
    path = ROOT + '/webots_exercises/C8_left_or_right/worlds/left_or_right.wbt'
    open(path, 'w').write(world)
    print(len(world), 'characters', path)
