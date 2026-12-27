import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_museum_scene import *
import sys
from C4_shared_drawing_helpers import View, canvas, bot, walls, BOXV
import C4_shared_slam_2d as SL

do = do_(sys.argv[1:])

# FIGURE C4_part2_topic5_keyframes.png
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_keyframes_and_dense_map.py kf
if do('kf'):
    Z = np.load('/tmp/robotics/C4/tour.npz')
    I, K = Z['I'], Z['K']
    r = np.random.default_rng(0)
    g = [cv2.cvtColor(np.clip(a + r.normal(size=a.shape) * 3, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY) for a in I]
    orb = cv2.ORB_create(500)
    kf = [0]
    sh = []

    def start(i):
        kp = sorted(orb.detect(g[i]), key=lambda k: -k.response)
        o = []
        [o.append(k.pt) for k in kp if all((k.pt[0] - u[0]) ** 2 + (k.pt[1] - u[1]) ** 2 > 100 for u in o)]
        return np.float32(o[:150]).reshape(-1, 1, 2)

    p = start(0)
    n0 = len(p)
    for i in range(1, len(I)):
        q, st, _ = cv2.calcOpticalFlowPyrLK(g[i - 1], g[i], p, None, winSize=(17, 17), maxLevel=3)
        b, s2, _ = cv2.calcOpticalFlowPyrLK(g[i], g[i - 1], q, None, winSize=(17, 17), maxLevel=3)
        ok = (st.ravel() > 0) & (s2.ravel() > 0) & (np.linalg.norm((b - p).reshape(-1, 2), axis=1) < 1)
        v = q.reshape(-1, 2)
        ok &= (v[:, 0] > 2) & (v[:, 0] < 638) & (v[:, 1] > 2) & (v[:, 1] < 398)
        p = q[ok]
        sh.append(len(p) / n0)
        if len(p) < 0.6 * n0:
            kf.append(i)
            p = start(i)
            n0 = max(1, len(p))
    print(len(I), 'pictures', len(kf), 'keyframes', kf)
    W, H = 1240, 820
    c = canvas(W, H, [(0, W, f'{len(I)} pictures, only {len(kf)} are kept', '')])
    V = View(30, 66, 1180)
    from C4_shared_drawing_helpers import SEG
    from C4_part1_pictures_map_types import fpoly

    walls(c, V, (0.62, 0.68, 0.73), 4)
    for i in kf:
        a = K[i]
        q = [V((a[0] + 0.75 * c_(a[2] + s), a[1] + 0.75 * s_(a[2] + s))) for s in (-0.49, 0.49)]
        fpoly(c, [V(a)] + q, SENSE, 0.35)
        c.line([V(a)] + q, SENSE, 3, close=True)
    [c.circ(*V(a), 3, fill=GRY) for a in K]
    [c.circ(*V(K[i]), 8, fill=ACT) for i in kf]
    cv2.imwrite(AS + 'C4_part2_topic5_keyframes.png', c.arr()[..., ::-1])
    json_ = dict(n=len(I), k=len(kf))
    import json

    json.dump(json_, open('C4/C4_part2_keyframes.json', 'w'))

# FIGURE C4_part2_opening_three_maps.png
#        C4, part 2 | Opening
#        only this one: python3 C4/C4_part2_keyframes_and_dense_map.py dense
if do('dense'):
    w, h = 600, 440
    M = Mus(w, h, 46, 2)
    eye, tgt = np.array([4.6, 3.0, 1.4]), np.array([1.7, 6.6, 1.35])
    M.look(eye, tgt)
    a = M.rgb()
    d = M.depth()
    d = cv2.resize(d, (w, h)) if d.shape[0] != h else d
    r = np.random.default_rng(0)
    W, H = 1860, 560
    c = Cv(W, H)
    for i, (t, u) in enumerate((('Sparse', 'enough to know where I am'), ('Dense', 'enough not to bump into it'), ('Like a photo', 'enough to look at it'))):
        panel(c, i * 624, 612, H, t, u, sz=38)
    q = c.arr()
    orb = cv2.ORB_create(900, fastThreshold=12)
    kp = orb.detect(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY))
    s = np.full((h, w, 3), (23, 33, 43), np.uint8)
    for k in kp:
        x, y = int(k.pt[0]), int(k.pt[1])
        cv2.circle(s, (x, y), 2, tuple(int(v) for v in np.clip(a[y, x].astype(float) * 1.15, 0, 255)), -1, cv2.LINE_AA)
    f = h / 2 / math.tan(math.radians(23))
    yy, xx = np.mgrid[0:h, 0:w]
    P = np.dstack([(xx - w / 2) / f * d, (yy - h / 2) / f * d, d])
    gx = np.gradient(P, axis=1)
    gy = np.gradient(P, axis=0)
    n = np.cross(gx, gy)
    n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9
    n[n[..., 2] > 0] *= -1
    L = np.array([-0.45, -0.62, -0.65])
    sd = np.clip((n @ L) / np.linalg.norm(L), 0, 1)
    m = (70 + 165 * sd)[..., None] * np.array([0.86, 0.95, 1.0])
    m[d > 25] = (23, 33, 43)
    m = np.clip(m, 0, 255).astype(np.uint8)
    print(len(kp), d.min(), d.max())
    for i, z in enumerate((s, m, a)):
        q[108 : 108 + h, i * 624 + 6 : i * 624 + 606] = z
    cv2.imwrite(AS + 'C4_part2_opening_three_maps.png', q[..., ::-1])
