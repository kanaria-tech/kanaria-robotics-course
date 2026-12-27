"""Runs the code of the slides and of the book chapter of C3, part 1, and calculates the answers of "Check yourself" again.
python3 C3/C3_part1_check_code_on_slides.py        first run C3_part1_deeper.py ratio
The training program of C3.G20 needs PyTorch. It is run with ../work/venv_torch/bin/python if this exists."""

import os, re, subprocess, sys
from math import degrees, tan, radians

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import cv2
import numpy as np
from C3_part1_pnp_example import picture  # the test picture with marker 7, and the output of the standalone program

read = lambda f: open(f, encoding='utf8').read()
slides = lambda x: re.findall(r'D\.code\(\s*s,\s*`(.*?)`', read(f'{ROOT}/C3/C3_part1_deck_slides_{x}.js'), re.S)
book = re.findall(r'\\begin\{lstlisting\}\n(.*?)\\end\{lstlisting\}', read(ROOT + '/../book/chapters/C3_1.tex'), re.S)
pick = lambda codes, word: next(c for c in codes if word in c)


def run(code, **known):
    names = {'np': np, 'cv2': cv2, **known}
    exec(code, names)
    return names


Q = np.load('/tmp/robotics/C3/mt_truth.npz')  # the two pictures of the room, made by C3_part1_deeper.py ratio
views = [Q['a'], Q['b']]
grey = [cv2.cvtColor(v, cv2.COLOR_RGB2GRAY) for v in views]
finder = cv2.SIFT_create(700)
(ka, list_a), (kb, list_b) = (finder.detectAndCompute(g, None) for g in grey)
K = np.array([[float(Q['F']), 0, views[0].shape[1] / 2], [0, float(Q['F']), views[0].shape[0] / 2], [0, 0, 1.0]])
for name, codes in (('slides', slides('b') + slides('c') + slides('masks_deeper')), ('book', book)):
    print('=====', name)
    Z = np.full((480, 640), 0.74)
    Z[0] = 0
    p = run(pick(codes, 'np.mgrid'), Z=Z)['points']
    print('point cloud', p.shape, 'pixel (357, 150):', p[149 * 640 + 357].round(3))
    code = re.sub(r'picture = .*\n', '', pick(codes, 'solvePnPGeneric'))
    run(code, picture=picture)
    run(code, picture=np.full_like(picture, 255))  # no marker: must end without an error and without output
    good = run(pick(codes, 'knnMatch'), list_a=list_a, list_b=list_b)['good']
    a, b = np.float64([ka[m.queryIdx].pt for m in good]), np.float64([kb[m.trainIdx].pt for m in good])
    r = run(pick(codes, 'findEssentialMat'), a=a, b=b, K=K)
    print('ratio test', len(good), 'pairs; E:', int((r['vote'] > 0).sum()), 'agree,', r['n'], 'in front, length of t', round(float(np.linalg.norm(r['t'])), 3))

    class tag:  # a marker turned by 30 degrees, 0.5 m away, camera of the exercise
        u, height, height_left, height_right = 160, 277.1 * 0.16 / 0.5, 277.1 * 0.16 / 0.46, 277.1 * 0.16 / 0.54

    where_is = run(pick(codes, 'def where_is').replace('F = 200', 'F = 277.1'))['where_is']
    w = where_is(tag)
    print('where_is', round(w[0], 3), round(w[1], 3), round(degrees(w[2]), 1), end='  ')
    tag.height, tag.height_left, tag.height_right = 15.5, 15, 16  # far away: the sine would be 1.15
    print('far away', round(where_is(tag)[0], 2), round(degrees(where_is(tag)[2])))
    torch = ROOT + '/../work/venv_torch/bin/python'
    if os.path.exists(torch):
        print('training of C3.G20:', subprocess.run([torch, '-'], input=pick(codes, 'cross_entropy'), text=True, capture_output=True, check=True).stdout.strip().replace('\n', ' | '))
print('check yourself:', (500 - 320) * 3 / 554, 0.4 * 554 / 100, 554 * 0.2 / 50, 554 * 0.1 / 50, 80 / 16, 45 / 50, 45 / 60, '   exercise: F =', 160 / tan(radians(30)))

# notes of "The number checks itself": 50 markers of 120 pixels, a part of the black border is hidden
marks, r = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50), np.random.default_rng(1)
finder = cv2.aruco.ArucoDetector(marks, cv2.aruco.DetectorParameters())
for name in ('nothing', 'light finger', 'thin dark cable', 'one corner'):
    off = []
    for n in range(50):
        im = np.full((400, 400), 235, np.uint8)
        im[140:260, 140:260] = cv2.aruco.generateImageMarker(marks, n, 120)
        p = int(r.integers(155, 225))
        if name == 'light finger':
            im[100:180, p:p + 20] = 190
        elif name == 'thin dark cable':
            im[60:170, p:p + 5] = 40
        elif name == 'one corner':
            cv2.circle(im, (140, 140), 16, 190, -1)
        im = np.clip(cv2.GaussianBlur(im, (3, 3), 0) + r.normal(0, 2, im.shape), 0, 255).astype(np.uint8)
        four, numbers, _ = finder.detectMarkers(im)
        if numbers is not None and n in numbers:
            off.append(np.hypot(*(four[list(numbers.ravel()).index(n)][0][0] - 139.5)))
    print('hidden:', name, '| found', len(off), 'of 50', f'| first corner typically {np.median(off):.1f} pixels off' if off else '')
