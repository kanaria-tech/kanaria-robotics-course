"""The marker program of slide "Pose of a marker in code" (C3.G6): makes a test picture, runs the program, prints its output.
python3 C3/C3_part1_pnp_example.py"""

import cv2, numpy as np

# ---- a test picture: marker 7, 16 cm, 10 cm to the right, 5 cm above the middle, 1 m ahead, turned by 25 degrees
F, W, H = 554.26, 640, 480
place_, a = np.array([0.10, -0.05, 1.00]), np.radians(25)
Rm = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]) @ np.diag([1, -1, -1.0])  # marker: x right, y up, z out of the paper
n = 60
tile = np.full((9 * n, 9 * n), 245, np.uint8)
tile[3 * n // 2 : 15 * n // 2, 3 * n // 2 : 15 * n // 2] = cv2.aruco.generateImageMarker(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50), 7, 6 * n, borderBits=1)
h = 0.16 * 9 / 6 / 2
P = np.array([[-h, h, 0], [h, h, 0], [h, -h, 0], [-h, -h, 0]]) @ Rm.T + place_
k = 4  # draw four times larger, then make smaller: soft edges as in a real picture
q = np.float32(np.column_stack([F * P[:, 0] / P[:, 2] + 320, F * P[:, 1] / P[:, 2] + 240])) * k
M = cv2.getPerspectiveTransform(np.float32([[0, 0], [9 * n, 0], [9 * n, 9 * n], [0, 9 * n]]) - 0.5, q)
big = cv2.warpPerspective(tile, M, (W * k, H * k), borderValue=205)
picture = cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA)
picture = np.clip(picture + np.random.default_rng(0).normal(0, 2, picture.shape), 0, 255).astype(np.uint8)

# ---- from here on: the program of the slide
K = np.array([[554, 0, 320], [0, 554, 240], [0, 0, 1.0]])
S = 0.16
square = np.float32([[-S, S, 0], [S, S, 0], [S, -S, 0], [-S, -S, 0]]) / 2

family = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
rules = cv2.aruco.DetectorParameters()
rules.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
finder = cv2.aruco.ArucoDetector(family, rules)

corners, numbers, _ = finder.detectMarkers(picture)
for four, n in zip(corners, [] if numbers is None else numbers.ravel()):
    k, turns, places, errors = cv2.solvePnPGeneric(square, four, K, None, flags=cv2.SOLVEPNP_IPPE_SQUARE)
    print(n, places[0].ravel().round(3), errors.ravel().round(2))
    # ---- not on the slide: the angle of both answers around the vertical axis
    print('   angles', [round(float(np.degrees(np.arctan2(-cv2.Rodrigues(t)[0][2, 0], cv2.Rodrigues(t)[0][0, 0]))), 1) for t in turns], 'second place', places[1].ravel().round(3))
print('empty picture:', finder.detectMarkers(np.full((H, W), 200, np.uint8))[1])
