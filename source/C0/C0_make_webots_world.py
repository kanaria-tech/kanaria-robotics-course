"""Writes the world and the two pictures of the exercise "Only good biscuits".   .venv/bin/python C0/C0_make_webots_world.py

-> webots_exercises/C0_good_biscuits/worlds/good_biscuits.wbt and worlds/textures/biscuit.png, biscuit_plain.png, belt.png
Everything is our own: boxes, cylinders and small drawings. The biscuits are not in the world: the program of the exercise bakes them.
x: along the belt, y: away from the viewer, z: up, 0 is the top of the belt. Metres."""
import math
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'webots_exercises/C0_good_biscuits'
sys.path[:0] = [str(ROOT / 'lib')]
from webots_viewpoint import vp  # noqa: E402

DARK, TEAL, ORANGE, AMBER, GREY, WHITE, RED = '0.13 0.19 0.24', '0.04 0.54 0.56', '0.89 0.34 0.18', '0.95 0.66 0.23', '0.62 0.67 0.72', '0.96 0.96 0.94', '0.80 0.12 0.10'
BELT = '0.075 0.20 0.42'
GLOVE_X, TRAY, BIN = 0.272, (0.655, -0.20, 7, 8), (-0.02, -0.41, 10, 4)        # the same places stand in tools.py


# ---------------------------------------------------------------- the pictures on top of the biscuits, 64 mm x 64 mm
def biscuit(face, n=512, sad=False):
    r = np.random.default_rng(7)
    y, x = np.mgrid[0:n, 0:n] * 64.0 / n - 32.0
    d = np.hypot(x, y)
    a = np.array([242, 184, 100.0]) * np.ones((n, n, 1))                      # red, green, blue
    big = cv2.GaussianBlur(r.normal(size=(n, n)), (0, 0), 22)
    fine = cv2.GaussianBlur(r.normal(size=(n, n)), (0, 0), 2.2)
    a *= (1 + 0.035 * big / big.std() + 0.03 * fine / fine.std())[..., None]
    rim = np.clip((d - 24.5) / 6, 0, 1)[..., None]
    a = a * (1 - rim) + a * np.array([0.80, 0.70, 0.58]) * rim               # the edge is a little darker
    if face:
        for k in range(16):                                                  # small holes near the edge, as in many biscuits
            q = 2 * math.pi * k / 16
            hole = np.clip(1.5 - np.hypot(x - 22.5 * math.cos(q), y - 22.5 * math.sin(q)), 0, 1)[..., None]
            a = a * (1 - 0.35 * hole)
        up = -y                                                              # rows of a picture run downwards
        ink = np.clip(3.6 - np.hypot(x - 8.5, (up - 7) * 0.8), 0, 1)
        ink = np.maximum(ink, np.clip(3.6 - np.hypot(x + 8.5, (up - 7) * 0.8), 0, 1))
        mouth = up if not sad else -up - 17.5                                # a sad mouth is the same mouth upside down, in the same place
        arc = np.abs(np.hypot(x, mouth - 1.5) - 13.0)
        low = (mouth - 1.5) < -0.42 * np.hypot(x, mouth - 1.5)
        ink = np.maximum(ink, np.clip(1.9 - arc, 0, 1) * low)
        for s in (-1, 1):                                                    # round ends of the mouth
            q = -math.asin(0.42)
            ink = np.maximum(ink, np.clip(1.9 - np.hypot(x - s * 13 * math.cos(q), mouth - 1.5 - 13 * math.sin(q)), 0, 1))
        a = a * (1 - ink[..., None]) + np.array([92, 48, 28.0]) * ink[..., None]
    return np.clip(a, 0, 255).astype(np.uint8)


def belt(n=256):
    r = np.random.default_rng(3)
    a = np.ones((n, n, 3)) * 235
    a *= (1 + 0.05 * cv2.GaussianBlur(r.normal(size=(n, n)), (0, 0), 1.0))[..., None]
    a[:, ::16] *= 0.94
    return np.clip(a, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the world
def look(colour, rough=0.7, more=''):
    return f'appearance PBRAppearance {{ baseColor {colour} roughness {rough} metalness 0 {more}}}'


def box(x, y, z, colour, at='0 0 0', more='', rough=0.7, turn=''):
    return f'Pose {{ translation {at} {turn} children [ Shape {{ {look(colour, rough, more)} geometry Box {{ size {x} {y} {z} }} }} ] }}'


def tube(radius, height, colour, at='0 0 0', turn='', more=''):
    return f'Pose {{ translation {at} {turn} children [ Shape {{ {look(colour, 0.6, more)} geometry Cylinder {{ radius {radius} height {height} subdivision 40 }} }} ] }}'


LYING = 'rotation 1 0 0 1.5708'                                             # the axis of a cylinder along y


def world():
    s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C0: can you see it without a network?"
    "A camera looks at biscuits on a belt. A program without a network decides, and a boxing glove takes the bad ones off."
  ]
  title "C0 - Only good biscuits"
  basicTimeStep 20
}
'''
    s += 'Viewpoint {\n  ' + '\n  '.join(vp([0.30, -1.80, 1.75], [0.30, 0.17, 0.05], 0.80).split(';')) + '\n}\n'
    s += f'''Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.8 }}
DEF LAMP DirectionalLight {{ ambientIntensity 0.35 direction 0.05 0.12 -1 intensity 1.25 castShadows FALSE }}
DEF SUN SpotLight {{ ambientIntensity 0 attenuation 0 0 1 beamWidth 0.097 color 1 0.86 0.62 cutOffAngle 0.10 direction 0.35 -0.45 -0.82 intensity 0 location -1.4 1.35 2.46 radius 20 castShadows FALSE }}
Pose {{ translation 0.35 0 -0.36 children [ {box(3.4, 2.4, 0.02, '0.80 0.82 0.82', rough=0.95)} ] }}
Pose {{
  translation -0.13 0 -0.005
  children [
    Shape {{ appearance PBRAppearance {{ baseColor {BELT} roughness 0.95 metalness 0 baseColorMap ImageTexture {{ url [ "textures/belt.png" ] }} textureTransform TextureTransform {{ scale 12 3 }} }} geometry Box {{ size 1.42 0.24 0.01 }} }}
    {tube(0.03, 0.24, DARK, '-0.71 0 -0.03', LYING)} {tube(0.03, 0.24, DARK, '0.71 0 -0.03', LYING)}
    {box(1.42, 0.02, 0.05, GREY, '0 0.132 -0.012')} {box(1.42, 0.02, 0.05, GREY, '0 -0.132 -0.030')}
    {' '.join(box(0.03, 0.03, 0.30, DARK, f'{x} {y} -0.19') for x in (-0.6, 0.6) for y in (-0.11, 0.11))}
  ]
}}
'''
    s += f'''Pose {{
  translation 0 0 0.47
  children [ {box(0.06, 0.05, 0.06, AMBER)} {tube(0.018, 0.03, DARK, '0 0 -0.04')} {box(0.03, 0.03, 0.80, DARK, '0 0.18 -0.35')} {box(0.03, 0.19, 0.03, DARK, '0 0.10 0.04')} ]
}}
DEF HOOD Pose {{
  translation 0 0 5
  children [ {box(0.004, 0.23, 0.36, WHITE, '-0.135 0 0.235', '')} {box(0.004, 0.23, 0.36, WHITE, '0.135 0 0.235', '')} {box(0.27, 0.004, 0.36, WHITE, '0 0.115 0.235', '')} {box(0.27, 0.004, 0.36, WHITE, '0 -0.115 0.235', '')} {box(0.27, 0.23, 0.006, WHITE, '0 0 0.418', '')} ]
}}
Pose {{ translation {GLOVE_X} 0.42 0.035 children [ {box(0.10, 0.20, 0.10, GREY, '0 0.05 0')} {box(0.03, 0.03, 0.40, DARK, '0 0.05 -0.2')} ] }}
DEF GLOVE Pose {{
  translation {GLOVE_X} 0.215 0.035
  children [
    {tube(0.012, 0.22, DARK, '0 0.14 0', LYING)}
    Transform {{ translation 0 0 0 scale 1 0.95 0.85 children [ Shape {{ {look(RED, 0.4)} geometry Sphere {{ radius 0.042 subdivision 4 }} }} ] }}
    Transform {{ translation -0.030 0.012 0.012 scale 0.8 1.2 0.8 children [ Shape {{ {look(RED, 0.4)} geometry Sphere {{ radius 0.022 subdivision 4 }} }} ] }}
    {tube(0.028, 0.035, WHITE, '0 0.048 0', LYING)}
  ]
}}
'''
    x, y, nx, ny = TRAY
    w, d = nx * 0.066, ny * 0.066
    s += f'''Pose {{ translation {x + w / 2 - 0.033:.4f} {y + d / 2 - 0.033:.4f} -0.06 children [ {box(w + 0.02, d + 0.02, 0.006, '0.93 0.89 0.80')} {box(w + 0.03, 0.008, 0.035, TEAL, f'0 {d / 2 + 0.012:.4f} 0.014')} {box(w + 0.03, 0.008, 0.035, TEAL, f'0 {-d / 2 - 0.012:.4f} 0.014')} {box(0.008, d + 0.03, 0.035, TEAL, f'{w / 2 + 0.012:.4f} 0 0.014')} {box(0.008, d + 0.03, 0.035, TEAL, f'{-w / 2 - 0.012:.4f} 0 0.014')} ] }}
'''
    x, y, nx, ny = BIN
    w, d = nx * 0.066, ny * 0.066
    s += f'''Pose {{ translation {x + w / 2 - 0.033:.4f} {y + d / 2 - 0.033:.4f} -0.10 children [ {box(w + 0.02, d + 0.02, 0.006, '0.45 0.48 0.52')} {box(w + 0.03, 0.008, 0.05, DARK, f'0 {d / 2 + 0.012:.4f} 0.02')} {box(w + 0.03, 0.008, 0.05, DARK, f'0 {-d / 2 - 0.012:.4f} 0.02')} {box(0.008, d + 0.03, 0.05, DARK, f'{w / 2 + 0.012:.4f} 0 0.02')} {box(0.008, d + 0.03, 0.05, DARK, f'{-w / 2 - 0.012:.4f} 0 0.02')} ] }}
'''
    fov = 2 * math.atan(0.096 / 0.40)                                       # 192 mm for 128 pixels, 0.40 m above the top of a biscuit
    s += f'''DEF SHOP Pose {{ children [ ] }}
DEF INSPECTOR Robot {{
  translation 0 0 0.408
  children [
    Camera {{ rotation 0.57735 -0.57735 -0.57735 -2.0944 name "camera" fieldOfView {fov:.5f} width 128 height 96 antiAliasing TRUE near 0.02 }}
    Display {{ name "board" width 1200 height 240 }}
  ]
  name "inspector"
  controller "inspector"
  supervisor TRUE
  window "course_panel"
}}
'''
    return s


if __name__ == '__main__':
    t = FOLDER / 'worlds/textures'
    t.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(t / 'biscuit.png'), cv2.resize(biscuit(True), (256, 256), interpolation=cv2.INTER_AREA)[..., ::-1])
    cv2.imwrite(str(t / 'biscuit_plain.png'), cv2.resize(biscuit(False), (64, 64), interpolation=cv2.INTER_AREA)[..., ::-1])
    cv2.imwrite(str(t / 'belt.png'), belt()[..., ::-1])
    (FOLDER / 'worlds/good_biscuits.wbt').write_text(world())
    print('written')
