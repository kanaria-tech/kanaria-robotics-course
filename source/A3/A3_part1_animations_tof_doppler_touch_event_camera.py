import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

do = do_(sys.argv[1:])
# ---- lidar: pulse and stopwatch, then the scan

# FIGURE A3_part1_slide25_topic2_tof.gif
#        A3, part 1, "A laser scanner is a stopwatch for light" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_animations_tof_doppler_touch_event_camera.py tof
if do('tof'):
    W, H = 1240, 640
    fr = []
    R = Room(320, 200, 50)
    o = np.array([0, 0, 0.18])
    n = 360
    an = np.radians(np.arange(n))
    D, _ = rays(R.m, R.d, o, [(c_(a), s_(a), 0) for a in an], skip_glass=True)
    D = D + np.random.default_rng(0).normal(size=n) * 0.01
    N = 120
    for f in range(N):
        c = Cv(W, H)
        panel(c, 0, 560, H, 'One pulse of light', 'wall 3.00 m away')
        u = (f % 60) / 60
        x0, x1 = 96, 500
        T = 20.01
        t = min(1, u / 0.72)
        X = x0 + (x1 - x0) * (2 * t if t < 0.5 else 2 - 2 * t)
        c.rrect(x1 + 4, 130, 26, 250, 4, fill=GRY)
        c.rrect(30, 205, 66, 100, 12, fill=INK)
        c.circ(92, 235, 13, fill=SENSE)
        c.circ(92, 276, 13, fill=THINK)
        y = 235 + 41 * t
        out = t < 0.5
        q = X - (44 if out else -44)
        c.line([(max(x0, q) if out else min(x1, q), 235 if out else 276), (X, 235 if out else 276)], ACT if out else THINK, 10)
        c.circ(X, 235 if out else 276, 11, fill=ACT if out else THINK)
        c.text(24, 440, 'stopwatch', 30, GRY)
        c.text(24, 510, f'{t*T:.1f} ns', 66, INK, True)
        c.text(24, 572, 'distance = c × time / 2', 32, INK, True)
        c.text(24, 612, '= 3.00 m' if t >= 1 else ' ', 34, ACT, True)
        panel(c, 580, 660, H, 'The beam turns', '360 measurements per turn')
        P = lambda p: (720 + p[0] * 92, 356 - p[1] * 92)
        k = int(n * (f + 1) / (N - 22))
        k = min(k, n)
        for a, q in list(zip(an, D))[:k]:
            if q == q:
                c.circ(*P((q * c_(a), q * s_(a))), 4, fill=ACT)
        if k < n:
            a, q = an[k - 1], D[k - 1]
            q = q if q == q else 5
            c.line([P((0, 0)), P((q * c_(a), q * s_(a)))], SENSE, 4)
        c.bot(*P((0, 0)), 0, 17)
        c.text(1216, 46, f'{k} points', 32, ACT, True, 'r')
        fr.append(c.arr())
    write_gif(fr[-1:] * 24 + fr, GIF + 'A3_part1_slide25_topic2_tof.gif', 18, 64, dither='none')
# ---- radar: Doppler

# FIGURE A3_part1_slide27_topic2_dop.gif
#        A3, part 1, "Radar measures how fast something approaches" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_animations_tof_doppler_touch_event_camera.py dop
if do('dop'):
    W, H = 1240, 600
    fr = []
    N = 100
    lam = 46.0
    for f in range(N):
        c = Cv(W, H)
        for r, (v, t1, t2, col) in enumerate(
            ((0, 'Standing still', 'the echo has the same rhythm', GRN), (-2.3, 'Coming closer', 'the waves of the echo are pushed together', ACT))
        ):
            y = r * 304
            c.rrect(1, y + 1, 1238, 294, 18, fill=LT)
            c.text(24, y + 44, t1, 34, INK, True)
            c.text(310, y + 44, t2, 30, GRY)
            x0 = 112
            sp = 11.5
            xc = 1000 if v == 0 else 1100 + v * f
            c.rrect(30, y + 120, 80, 110, 14, fill=INK)
            c.circ(106, y + 150, 13, fill=SENSE)
            c.circ(106, y + 200, 13, fill=col)
            k = c.c
            k.save()
            k.rectangle(x0 + 10, y + 60, xc - x0 - 10, 230)
            k.clip()
            xs = np.arange(x0 + 10, xc, 3.0)
            c.line([(x, y + 142 + 26 * s_(2 * pi * (x - x0 - sp * f) / lam)) for x in xs], SENSE, 5)
            le = lam * (sp - abs(v)) / (sp + abs(v))
            ph = 2 * pi * ((x0 - sp * f) / lam)
            c.line([(x, y + 212 + 26 * s_(2 * pi * (-(x - x0) - sp * f) / le * 1.0)) for x in xs], col, 5)
            k.restore()
            c.rrect(xc, y + 128, 96, 74, 14, fill=THINK)
            c.circ(xc + 24, y + 206, 15, fill=INK)
            c.circ(xc + 72, y + 206, 15, fill=INK)
            if v:
                c.arrow(xc + 48, y + 100, xc - 34, y + 100, INK, 5, 18)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_slide27_topic2_dop.gif', 20, 48, dither='none')
# ---- event camera from rendered frames

# FIGURE A3_part1_slide38_topic7_event.gif
#        A3, part 1, "A camera that reports only changes" | topic A3.7 Touch and beyond
#        only this one: python3 A3/A3_part1_animations_tof_doppler_touch_event_camera.py event
if do('event'):
    w, h = 600, 400
    sp = mujoco.MjSpec()
    room(sp, False)
    g(sp.worldbody, SP, [0.075, 0, 0], (1.4, 0, 0.5), (0.95, 0.45, 0.12, 1))
    sp.visual.map.znear = 0.02
    R = Robot(spec=sp, w=w, h=h, ss=1, fovy=46, amb=0.5)
    gi = max(i for i in range(R.m.ngeom) if R.m.geom_type[i] == SP)
    eye = np.array([0, 0, 0.55])
    v = np.array([1.5, -0.05, 0])
    R.view(eye + v, np.linalg.norm(v), math.degrees(math.atan2(v[1], v[0])), 0)
    fps = 1200
    T = 0.42
    n = int(T * fps)
    L = None
    ims = []
    ev = []
    r = np.random.default_rng(0)
    for k in range(n):
        t = k / fps
        R.m.geom_pos[gi] = [1.5, 0.85 - 4.2 * t, 0.42 + 2.0 * t - 4.905 * t * t]
        im = R.frame()[..., :3]
        ims.append(im)
        g_ = np.log(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32) + 12)
        if L is None:
            L = g_.copy()
            ev.append(np.zeros_like(g_, np.int8))
            continue
        d = g_ - L
        e = (d > 0.22).astype(np.int8) - (d < -0.22).astype(np.int8)
        L = np.where(e != 0, g_, L)
        ev.append(e)
    for k in (120, 121):  # four events for the table on the slide
        for sign in (1, -1):
            yy, xx = np.nonzero(ev[k] == sign)
            j = len(yy) // 2
            print('event at', round(k / fps * 1e6), 'us, pixel', xx[j], yy[j], 'brighter' if sign > 0 else 'darker')
    print('events', sum(int(np.abs(e).sum()) for e in ev), 'pixels per ordinary frame', w * h, 'complete pictures at 30 per second', n // 40, 'values', n // 40 * w * h)
    fr = []
    step = 5
    cw = 40
    acc = np.zeros((h, w), np.int32)
    for k in range(0, n, step):
        i = k // cw  # so many pictures are finished; picture i collected light from (i - 1) * cw to i * cw
        if k % cw == 0:
            blk = np.mean(np.stack(ims[(i - 1) * cw : i * cw]), 0) if i else np.full((h, w, 3), (241, 244, 246), np.uint8)
        e = np.sum(np.stack(ev[max(0, k - 9) : k + 1]), 0)
        E = np.full((h, w, 3), (26, 34, 44), np.uint8)
        m1 = cv2.dilate((e > 0).astype(np.uint8), np.ones((2, 2))) > 0
        m2 = cv2.dilate((e < 0).astype(np.uint8), np.ones((2, 2))) > 0
        E[m1] = (242, 169, 59)
        E[m2] = (60, 190, 196)
        a = np.full((520, 1240, 3), 255, np.uint8)
        a[60 : 60 + h, :w] = blk.astype(np.uint8)
        a[60 : 60 + h, 1240 - w :] = E
        c = from_arr(a)
        c.text(0, 42, 'Ordinary camera, 30 pictures per second', 30, INK, True)
        c.text(640, 42, 'Event camera, the last 8 ms', 30, INK, True)
        c.text(0, 506, f'time {k/fps*1000:.0f} ms', 32, INK, True)
        c.text(220, 506, f'picture {i}: light of {(i-1)*cw/fps*1000:.0f} to {i*cw/fps*1000:.0f} ms' if i else 'the first picture is not finished', 29, GRY)
        c.text(640, 506, 'orange: brighter    teal: darker    rest: silence', 30, INK, True)
        fr.append(c.arr())
    j = 60
    write_gif(fr[j:] + fr[:j], GIF + 'A3_part1_slide38_topic7_event.gif', 16, 128, dither='none')
    R.r.close()
# ---- tactile: a gel with a camera

# FIGURE A3_part1_slide37_topic7_tac.gif
#        A3, part 1, "A skin with a camera inside" | topic A3.7 Touch and beyond
#        only this one: python3 A3/A3_part1_animations_tof_doppler_touch_event_camera.py tac
if do('tac'):
    w, h = 620, 560
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    def nut(cx, cy, a):
        X = (xx - cx) * c_(a) + (yy - cy) * s_(a)
        Y = -(xx - cx) * s_(a) + (yy - cy) * c_(a)
        d = np.max([np.abs(X * c_(k * pi / 3) + Y * s_(k * pi / 3)) for k in range(3)], 0)
        hh = np.clip((118 - d) / 14, 0, 1)
        r = np.hypot(X, Y)
        hh *= np.clip((r - 58) / 10, 0, 1)
        return hh

    def view(dep, shift, cx, a):
        z = nut(cx, 280, a) * dep
        z = cv2.GaussianBlur(z, (0, 0), 2.2) + 0.45 * cv2.GaussianBlur(z, (0, 0), 26)
        gx = cv2.Sobel(z, cv2.CV_32F, 1, 0) * 7
        gy = cv2.Sobel(z, cv2.CV_32F, 0, 1) * 7
        nz = 1 / np.sqrt(1 + gx * gx + gy * gy)
        nx, ny = -gx * nz, -gy * nz
        im = np.zeros((h, w, 3), np.float32) + np.array([92, 96, 108], np.float32)
        for ang, col in ((90, (255, 70, 60)), (210, (60, 220, 110)), (330, (80, 110, 255))):
            l = (c_(math.radians(ang)), -s_(math.radians(ang)))
            im += np.clip(nx * l[0] + ny * l[1], 0, 1)[..., None] * np.array(col, np.float32) * 1.0
        im *= (0.75 + 0.25 * nz)[..., None]
        c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
        f = cv2.GaussianBlur(nut(cx, 280, a), (0, 0), 48)
        for X in range(40, w, 60):
            for Y in range(40, h, 60):
                q = f[Y, X] * 1.5
                c.circ(X + shift * q, Y, 5.5, fill=(0.08, 0.08, 0.1))
        return c.arr()

    N = 120
    fr = []
    for k in range(N):
        u = k / N
        dep = ease(u / 0.2) * (1 - ease((u - 0.88) / 0.10))
        sh = 0 if u < 0.34 else 26 * min(1, (u - 0.34) / 0.22)
        slip = 0 if u < 0.56 else min(1, (u - 0.56) / 0.26) * 92
        sh = sh if u < 0.56 else 26 - 8 * min(1, (u - 0.56) / 0.05)
        sh *= 1 if u < 0.88 else 0
        pressed = max(0, (dep - 0.64) / 0.36)  # the nut touches the gel when dep = 46 / (46 + 26) = 0.64
        im = view(pressed, sh, 240 + slip + sh * 0.5, 0.2)
        c = Cv(1240, 640)
        panel(c, 0, 560, H := 640, 'From the side', 'soft gel, lights and a camera')
        gy = 300
        c.rrect(60, 150, 440, 330 if 0 else 60, 14, fill=INK)
        c.text(280, 190, 'camera and lights', 29, WHITE, True, 'c')
        poly(c, [(230, 210), (330, 210), (430, gy), (130, gy)], SENSE, 0.18)
        x = 280 + (sh * 0.5 + slip) * 0.72
        d = 26 * dep
        c.rrect(70, gy, 420, 58, 12, fill=(0.72, 0.82, 0.86))
        ny_ = gy + 58 + (1 - dep) * 46 - d
        c.rrect(x - 72, ny_, 50, 54, 4, fill=AMB)
        c.rrect(x + 22, ny_, 50, 54, 4, fill=AMB)
        c.rrect(x - 72, ny_ + 20, 144, 34, 4, fill=AMB)
        if 0.34 <= u < 0.88:
            c.arrow(x + 84, ny_ + 34, x + 84 + 60, ny_ + 34, ACT, 7, 22)
        st = (
            ('nothing touches', GRY)
            if pressed < 0.03
            else (
                ('contact: shape appears', GRN)
                if u < 0.34
                else (
                    ('pulled: the dots move', AMB)
                    if u < 0.56
                    else ('slipping: grip harder!', ACT) if u < 0.82 else ('contact lost' if u > 0.93 else 'holding', GRY)
                )
            )
        )
        c.text(24, 560, st[0], 38, st[1] if st[1] != AMB else INK, True)
        c.text(24, 604, 'object: a hexagon nut', 30, GRY)
        a = c.arr()
        a[40:600, 620:] = im
        fr.append(a)
    fr = fr[52:] + fr[:52]
    write_gif(fr, GIF + 'A3_part1_slide37_topic7_tac.gif', 18, 160, dither='none')
