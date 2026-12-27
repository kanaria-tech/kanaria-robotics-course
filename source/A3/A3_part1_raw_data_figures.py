"""A3, part 1: what the sensors really deliver, and how they are fooled. All curves are simulated in this file; the models are written next to the numbers."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from room import *
from A3_part1_plot import Plot, save_png

do = do_(sys.argv[1:])
VIO, TEAL = THINK, SENSE


def tag(c, x, y, no, col, r=25):
    c.circ(x, y, r, fill=WHITE, stroke=col, w=5)
    c.text(x, y + 11, str(no), 34, col, True, 'c')


# FIGURE A3_part1_opening_glass_door.gif
#        A3, part 1, "The laser reports a free way, and there is a door" | Opening
#        only this one: python3 A3/A3_part1_raw_data_figures.py glass
if do('glass'):
    W, H = 1240, 640
    S, X0, YM = 169.0, 34, 215  # pixels per metre, left end, middle of the corridor
    GL, WA = 5.0, 6.9  # glass door and wall behind it, metres
    fps = 14
    X = lambda m: X0 + m * S

    def scene(front, sonic, crash, note, ncol):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 398, 18, fill=LT)
        c.text(24, 46, 'Corridor, seen from above', 33, INK, True)
        c.text(1216, 46, 'with laser and ultrasonic sensor' if sonic else 'with a laser only', 31, VIO if sonic else ACT, True, 'r')
        for y in (90, 340):
            c.line([(X(0) - 20, y), (X(WA), y)], INK, 9)
        c.line([(X(WA), 90), (X(WA), 340)], INK, 14)
        c.line([(X(GL), 96), (X(GL), 334)], (0.45, 0.74, 0.82), 11)
        c.text(X(GL) - 14, 378, 'glass door', 29, (0.16, 0.48, 0.58), True, 'r')
        c.text(X(WA) - 4, 378, 'wall', 29, INK, True, 'r')
        rx, r = X(front) - 42, 44
        if sonic:
            q = X(GL) - X(front)
            poly(c, [(X(front), YM)] + [(X(front) + q * c_(a) / max(c_(a), 0.9), YM + q * s_(a)) for a in np.linspace(-0.20, 0.20, 9)], VIO, 0.25)
        c.line([(X(front), YM), (X(WA) - 8, YM)], ACT, 5)
        c.circ(X(WA) - 8, YM, 11, fill=ACT)
        c.bot(rx, YM, 0, r)
        if crash:
            for a in (0.62, 0.92, 1.22):
                for sg in (-1, 1):
                    c.line([(X(GL) - 8 - p * c_(a), YM + sg * p * s_(a)) for p in (62, 96)], RED, 7)
        c.rrect(1, 416, 608, 222, 18, fill=LT)
        c.rrect(631, 416, 608, 222, 18, fill=LT)
        c.text(26, 462, 'laser reports', 31, ACT, True)
        c.text(26, 548, f'{WA-front:.1f} m', 74, ACT, True)
        c.text(250, 540, 'free way', 40, INK, True)
        c.text(26, 610, 'light passes through glass', 30, GRY)
        c.text(656, 462, 'ultrasonic sensor reports', 31, VIO if sonic else GRY, True)
        if sonic:
            c.text(656, 548, f'{GL-front:.1f} m', 74, VIO, True)
            c.text(880, 540, note, 40, ncol, True)
            c.text(656, 610, 'sound comes back from glass', 30, GRY)
        else:
            c.text(656, 540, 'not on board', 40, GRY)
            if crash:
                c.text(656, 610, 'The robot has hit the door.', 34, RED, True)
        return c.arr()

    fr = []
    n = 46
    for i in range(n + 1):
        fr.append(scene(1.3 + 3.7 * i / n, False, i == n, '', INK))
    fr += [fr[-1]] * 24
    st = 4.5
    for i in range(40):
        u = i / 39
        f_ = 1.3 + (st - 1.3) * (u if u < 0.8 else 0.8 + 0.2 * (1 - (1 - (u - 0.8) / 0.2) ** 2))
        fr.append(scene(f_, True, False, 'stop' if GL - f_ < 1.1 else 'free way', RED if GL - f_ < 1.1 else INK))
    last = scene(st, True, False, 'stop', RED)
    write_gif(fr + [last] * 6, GIF + 'A3_part1_opening_glass_door.gif', fps, 64, dither='none', hold_last=26)

# FIGURE A3_part1_topic1_imu_curves.png
#        A3, part 1, "A gyroscope feels turning, and hardly anything else" | topic A3.1 Sensing the robot itself
#        Simulation: 100 values per second; a phone is held still, tilted forwards by 20 degrees, held, tilted back, then pushed to and fro.
#        x forward, y left, z up: tilting forwards is a positive turn about y, and the resting sensor then shows x = -sin(tilt). Noise: density of the BMI088 at 50 Hz bandwidth
#        only this one: python3 A3/A3_part1_raw_data_figures.py imu
if do('imu'):
    r = np.random.default_rng(5)
    dt = 0.01
    t = np.arange(0, 12, dt)
    sm = lambda a, b: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1))
    tilt = np.radians(20) * (sm(2.6, 3.4) - sm(6.2, 7.0))
    push = 0.5 * np.sin(2 * pi * (t - 8.6) / 1.6) * ((t > 8.6) & (t < 10.2))
    acc = np.c_[-np.sin(tilt) + push, 0 * t, np.cos(tilt)] + r.normal(size=(len(t), 3)) * np.array([160e-6, 160e-6, 190e-6]) * math.sqrt(50) + [0.010, -0.014, 0.008]
    gyr = np.c_[0 * t, np.degrees(np.gradient(tilt, dt)), 0 * t] + r.normal(size=(len(t), 3)) * 0.014 * math.sqrt(50) + [0.4, 0.8, -0.5]
    print('imu: tilt phase x', acc[(t > 4) & (t < 6), 0].mean().round(2), 'z', acc[(t > 4) & (t < 6), 2].mean().round(2), 'push peak', acc[:, 0].max().round(2), 'gyro peak', gyr[:, 1].max().round(0))
    W, H = 1240, 760
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    ph = [(0, 2.6, 'held still'), (2.6, 7.0, 'tilted by 20°'), (7.0, 8.6, 'still'), (8.6, 10.2, 'pushed'), (10.2, 12, 'still')]
    A = Plot(c, (110, 128, 975, 240), (0, 12), (-0.75, 1.25))
    G = Plot(c, (110, 468, 975, 190), (0, 12), (-45, 45))
    for i, (a, b, n) in enumerate(ph):
        if i in (1, 3):
            A.span(a, b, AMB, 0.25)
            G.span(a, b, AMB, 0.25)
        c.text(A.X((a + b) / 2), 114, n, 30, INK, True, 'c')
    c.text(24, 50, 'Accelerometer: three curves, in g', 33, INK, True)
    c.text(24, 450, 'Gyroscope: three curves, in degrees per second', 33, INK, True)
    A.axes((), (-0.5, 0, 0.5, 1), fy=lambda v: f'{v:g}')
    G.axes(range(0, 13, 2), (-40, 0, 40), 'seconds', fx=str)
    for P, D in ((A, acc), (G, gyr)):
        for i, col in ((1, GREEN), (2, BLUE), (0, RED)):
            P.curve(t, D[:, i], col, 3.5)
        P.curve(t, D[:, 1], GREEN, 3.5) if P is G else None
    for n, i, y in (('x forward', 0, -0.20), ('z up', 2, 1.0)):
        c.text(1100, A.Y(y) + 10, n.split()[0], 34, (RED, GREEN, BLUE)[i], True)
        c.text(1124, A.Y(y) + 10, n.split()[1], 25, (RED, GREEN, BLUE)[i])
    c.text(1100, A.Y(0.12) + 10, 'y', 34, GREEN, True)
    c.text(1124, A.Y(0.12) + 10, 'left', 25, GREEN)
    c.text(1100, G.Y(18) + 10, 'about y', 27, GREEN, True)
    c.text(1100, G.Y(-6) + 10, 'x and z', 27, GRY, True)
    save_png(c, AS + 'A3_part1_topic1_imu_curves.png')

# FIGURE A3_part1_topic2_depth_holes.png
#        A3, part 1, "What a depth camera sends: a picture with holes" | topic A3.2 Sensing the world
#        the depth picture of the room (A3_part1_pictures_of_the_room.py four) with three marks
#        only this one: python3 A3/A3_part1_raw_data_figures.py holes
if do('holes'):
    im = cv2.imread(AS + 'A3_part1_slide18_topic2_s_depth.jpg')[..., ::-1]
    c = from_arr(cv2.resize(im, (1240, 775), interpolation=cv2.INTER_CUBIC))
    k = 1240 / 960
    for (x, y), aim, n in (((560, 420), (656, 384), 1), ((450, 60), None, 2), ((560, 170), (640, 190), 3)):
        if aim:
            c.arrow(x * k, y * k, aim[0] * k, aim[1] * k, WHITE, 5, 18)
        tag(c, x * k, y * k, n, INK, 34)
    save_png(c, AS + 'A3_part1_topic2_depth_holes.png')

# FIGURE A3_part1_topic2_laser_list.gif
#        A3, part 1, "What a laser scanner sends: a list of distances" | topic A3.2 Sensing the world
#        one turn of a 2D scanner in the room of this lecture, 1 distance per degree, noise 1 cm; plane 17 cm above the floor
#        only this one: python3 A3/A3_part1_raw_data_figures.py list
if do('list'):
    sp = mujoco.MjSpec()
    room(sp)
    m = sp.compile()
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    r = np.random.default_rng(1)
    an = np.arange(0, 360)
    D, _ = rays(m, d, np.array([0, 0, 0.172]), [(c_(math.radians(a)), s_(math.radians(a)), 0) for a in an])
    D = D + r.normal(size=360) * 0.01
    print('list: distances', D[:5].round(2), 'min', D.min().round(2), 'max', D.max().round(2))
    W, H = 1240, 640
    S = 104.0
    X = lambda a, q: (165 + q * c_(math.radians(a)) * S, 335 - q * s_(math.radians(a)) * S)
    fr = []
    N = 120
    for f in range(N + 1):
        n = min(360, f * 3)
        c = Cv(W, H)
        panel(c, 0, 760, H, 'One turn of the beam', '')
        panel(c, 780, 459, H, 'What the computer gets', '')
        c.text(804, 96, 'angle', 30, GRY)
        c.text(1010, 96, 'distance', 30, GRY)
        for a in range(0, n):
            c.circ(*X(a, D[a]), 5, fill=ACT)
        if n < 360:
            c.line([X(0, 0), X(n, D[n])], ACT, 5, 0.9)
            c.circ(*X(n, D[n]), 11, fill=ACT)
        c.bot(*X(0, 0), 0, 25)
        rows = [a for a in range(max(0, min(n, 359) - 8), min(n, 359) + 1)]
        for i, a in enumerate(rows):
            b = a == rows[-1]
            y = 146 + 48 * i
            if b and n < 360:
                c.rrect(796, y - 35, 426, 46, 8, fill=(0.99, 0.87, 0.82))
            c.text(870, y, f'{a}°', 34, INK, b, 'r')
            c.text(1118, y, f'{D[a]:.2f} m', 34, ACT if b else INK, b, 'r')
        c.text(804, 606, f'{min(n,360)} of 360 distances', 31, GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_topic2_laser_list.gif', 16, 64, dither='none', hold_last=40)

# FIGURE A3_part1_topic2_laser_fooled.png
#        A3, part 1, "Glass, black cloth and edges fool a laser" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_raw_data_figures.py fooled
if do('fooled'):
    W, H = 1240, 640
    c = Cv(W, H)
    P = [('Glass', 'the light goes through'), ('Black cloth', 'the light is swallowed'), ('An edge', 'the beam hits two things')]
    for i, (a, b) in enumerate(P):
        panel(c, i * 420, 400, H, a, b)
    dev = lambda x, y=300: (c.rrect(x - 40, y - 34, 62, 68, 12, fill=INK), c.circ(x + 22, y, 12, fill=ACT))
    y = 300
    # glass
    dev(66)
    c.line([(92, y), (352, y)], ACT, 6)
    c.line([(212, 170), (212, 430)], (0.45, 0.74, 0.82), 13)
    c.line([(364, 150), (364, 450)], INK, 14)
    c.circ(354, y, 13, fill=ACT)
    c.text(212, 158, 'pane', 29, (0.16, 0.48, 0.58), True, 'c')
    c.text(364, 138, 'wall', 29, INK, True, 'c')
    c.arrow(92, 486, 352, 486, ACT, 4, 15)
    c.arrow(352, 486, 92, 486, ACT, 4, 15)
    c.text(222, 526, 'reported: the wall', 31, ACT, True, 'c')
    c.text(24, 600, 'The pane is missing in the scan.', 29, INK)
    # black cloth
    x = 420
    dev(x + 66)
    poly(c, [(x + 92, y - 9), (x + 330, y - 9), (x + 330, y + 9), (x + 92, y + 9)], ACT, 1)
    c.rrect(x + 330, 170, 36, 260, 10, fill=(0.06, 0.07, 0.08))
    for k, (dx, dy) in enumerate(((-130, -62), (-150, -30), (-150, 34), (-128, 66))):
        c.line([(x + 326, y + dy * 0.12), (x + 326 + dx, y + dy)], ACT, 2.5, 0.75, [3, 9])
    c.text(x + 348, 158, 'cloth', 29, INK, True, 'c')
    c.text(x + 200, 486, 'little light comes back', 31, ACT, True, 'c')
    c.text(x + 200, 526, 'near: seen. Far: no answer', 29, GRY, False, 'c')
    c.text(x + 24, 600, 'No answer is not a free way.', 29, INK)
    # edge
    x = 840
    dev(x + 66)
    poly(c, [(x + 92, y - 3), (x + 352, y - 26), (x + 352, y + 2)], ACT, 0.55)
    poly(c, [(x + 92, y + 3), (x + 92, y - 3), (x + 205, y - 12), (x + 205, y + 14)], ACT, 0.55)
    c.rrect(x + 205, y + 2, 74, 128, 4, fill=AMB)
    c.line([(x + 364, 150), (x + 364, 450)], INK, 14)
    c.text(x + 242, y + 168, 'box', 29, INK, True, 'c')
    c.text(x + 364, 138, 'wall', 29, INK, True, 'c')
    c.circ(x + 300, y - 12, 14, fill=WHITE, stroke=RED, w=6)
    c.arrow(x + 268, 214, x + 293, y - 32, RED, 4, 14)
    c.text(x + 206, 200, 'reported here', 29, RED, True, 'c')
    c.text(x + 200, 526, 'a point in the empty air', 31, RED, True, 'c')
    c.text(x + 24, 600, 'Each gets half of the beam.', 29, INK)
    save_png(c, AS + 'A3_part1_topic2_laser_fooled.png')

# FIGURE A3_part1_topic2_echo_curves.png
#        A3, part 1, "What an ultrasonic sensor hears" | topic A3.2 Sensing the world
#        Model: 8 waves of 40 kHz; echo = wave, delayed by 2 d / 343 m/s, weaker with distance; noise; fixed threshold
#        only this one: python3 A3/A3_part1_raw_data_figures.py echo
if do('echo'):
    W, H = 1240, 760
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    r = np.random.default_rng(3)
    t = np.arange(0, 20, 0.02)  # ms
    TH = 0.30

    def env(d, a, w=0.16):
        t0 = 2 * d / 343 * 1000
        u = (t - t0) / w
        return a * np.where(u > 0, np.minimum(1, u) * np.exp(-np.maximum(0, u - 3) / 2.2), 0), t0

    rows = [('Wall, 1 m away', [(1.0, 0.95), (2.05, 0.20)], '1.01 m', GRN), ('Thick curtain, 1 m away', [(1.0, 0.17)], 'no echo', ACT), ('Smooth wall, turned away', [], 'no echo', ACT)]
    for i, (n, E, res, col) in enumerate(rows):
        y = 78 + i * 218
        P = Plot(c, (60, y, 900, 134), (0, 20), (-1.05, 1.05))
        c.rrect(P.X(0), y, P.X(1.2) - P.X(0), 134, 0, fill=(0.80, 0.84, 0.87))
        e = 1.0 * np.exp(-((t / 0.42) ** 2)) + 0.035
        for q, a in E:
            v, t0 = env(q, a)
            e = e + v
        s = np.abs(e + r.normal(size=len(t)) * 0.018)
        top = [P.P((a, b)) for a, b in zip(t, s)] + [P.P((a, -b)) for a, b in zip(t[::-1], s[::-1])]
        poly(c, top, VIO, 0.9)
        for q in (TH, -TH):
            c.line([P.P((1.2, q)), P.P((20, q))], RED, 2.5, 0.9, [10, 9])
        c.text(60, y - 18, n, 32, INK, True)
        if i == 0:
            hit = t[(t > 1.2) & (s > TH)][0]
            print('echo: first crossing ms', hit.round(2), '-> m', round(hit * 0.343 / 2, 3), 'true echo at', round(2 / 343 * 1000, 2))
            c.text(P.X(1.35), y + 14, 'its own sound,', 27, GRY)
            c.text(P.X(1.35), y + 128, 'not counted', 27, GRY)
            c.line([P.P((hit, -1.0)), P.P((hit, 1.0))], INK, 3)
            c.text(P.X(6.9), y + 14, 'first moment above the level: 5.9 ms', 28, INK, True)
            c.text(P.X(20), P.Y(TH) - 9, 'threshold', 27, RED, False, 'r')
            c.text(P.X(12.4), y + 128, 'second, weaker echo', 27, GRY)
        if i == 1:
            c.text(P.X(8.3), y + 14, 'the echo stays below the threshold', 28, INK, True)
        if i == 2:
            c.text(P.X(8.3), y + 14, 'the echo went somewhere else', 28, INK, True)
        c.rrect(985, y - 4, 230, 142, 14, fill=WHITE)
        c.text(1100, y + 38, 'the sensor says', 27, GRY, False, 'c')
        c.text(1100, y + 96, res, 48, col, True, 'c')
    P.axes(range(0, 21, 5), (), '', grid=False)
    c.text(960, 742, 'milliseconds after the sound was sent', 28, INK, False, 'r')
    save_png(c, AS + 'A3_part1_topic2_echo_curves.png')

# FIGURE A3_part1_topic2_radar_map.png
#        A3, part 1, "What a radar sends: a map of distance and speed" | topic A3.2 Sensing the world
#        Simulation of a 77 GHz radar: 1 GHz sweep in 60 us, 512 sweeps (30.7 ms), Hann windows, two Fourier transforms, noise
#        only this one: python3 A3/A3_part1_raw_data_figures.py radar
if do('radar'):
    c0 = 299792458.0
    fc, B, Tc, Ns, Nc = 77e9, 1e9, 60e-6, 256, 512
    lam = c0 / fc
    print('radar: distance step m', c0 / 2 / B, 'speed step m/s', lam / 2 / (Nc * Tc), 'largest speed', lam / 4 / Tc)
    r = np.random.default_rng(0)
    n = np.arange(Ns) / Ns
    k = np.arange(Nc)
    s = r.normal(size=(Nc, Ns)) * 0.8 + 1j * r.normal(size=(Nc, Ns)) * 0.8
    T = [(3.0, 0.0, 0.35), (6.0, 1.2, 0.5), (6.1, 1.6, 0.22), (5.9, 0.8, 0.22), (9.0, 0.0, 1.0), (4.2, -0.9, 0.55)]
    for R, v, a in T:  # v > 0: comes closer
        fb = 2 * R * B / c0
        s += a * np.exp(2j * pi * (fb * n[None, :] + (2 * R / lam) - 2 * v * Tc * k[:, None] / lam * -1))
    w = np.hanning(Ns)[None, :] * np.hanning(Nc)[:, None]
    M = np.fft.fftshift(np.fft.fft2(s * w), axes=0)
    db = 20 * np.log10(np.abs(M) / np.abs(M).max())
    vs = np.fft.fftshift(np.fft.fftfreq(Nc, Tc)) * lam / 2
    Rs = np.arange(Ns) * c0 / 2 / B
    jv = np.abs(vs) < 2.02
    jr = Rs < 11.2
    Z = np.clip((db[jv][:, jr] + 48) / 48, 0, 1)
    W, H = 1240, 700
    from matplotlib import colormaps

    im = (colormaps['viridis'](cv2.resize(Z[::-1].astype(np.float32), (760, 510), interpolation=cv2.INTER_LINEAR))[..., :3] * 255).astype(np.uint8)
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    a = c.arr()
    a[60:570, 150:910] = im
    c = from_arr(a)
    P = Plot(c, (150, 60, 760, 510), (0, Rs[jr][-1]), (vs[jv][0], vs[jv][-1]))
    P.axes((0, 2, 4, 6, 8, 10), (-2, -1, 0, 1, 2), 'distance in metres', '', grid=False)
    c.text(150, 42, 'speed towards the radar, in m/s', 29, INK)
    wh = lambda x, y, s_, al='l', b=True: c.text(P.X(x), P.Y(y), s_, 30, WHITE, b, al)
    wh(5.5, 1.14, 'a person, coming', 'r')
    wh(4.2, -1.32, 'a trolley, leaving', 'c')
    wh(3.0, 0.28, 'a post', 'c')
    wh(9.0, 0.28, 'the wall', 'c')
    for i, (h, t1, t2) in enumerate((('person', '6.0 m away', '1.2 m/s towards us'), ('trolley', '4.2 m away', '0.9 m/s away from us'), ('post', '3.0 m away', 'stands still'), ('wall', '9.0 m away', 'stands still'))):
        y = 96 + i * 132
        c.text(936, y, h, 33, INK, True)
        c.text(936, y + 38, t1, 29, GRY)
        c.text(936, y + 74, t2, 29, GRY)
    c.text(936, 628, 'bright = strong echo', 28, INK, True)
    save_png(c, AS + 'A3_part1_topic2_radar_map.png')

# FIGURE A3_part1_topic7_wrist_curves.png
#        A3, part 1, "What the wrist feels when the hammer touches the table" | topic A3.7 Touch and beyond
#        Model: 0.50 kg, centre of mass 12 cm from the wrist; the table touches 19 cm from the wrist and takes over more and more force
#        only this one: python3 A3/A3_part1_raw_data_figures.py wrist
if do('wrist'):
    r = np.random.default_rng(2)
    t = np.arange(0, 8, 0.02)
    m_, xc, xt = 0.50, 0.12, 0.19
    Nmax = m_ * 9.81 * xc / xt
    N = Nmax * np.clip((t - 3.0) / 1.4, 0, 1)
    F = m_ * 9.81 - N
    M = m_ * 9.81 * xc - N * xt
    print('wrist: before', round(F[0], 2), round(M[0], 3), 'after', round(F[-1], 2), round(M[-1], 3), 'dM/dF', round((M[0] - M[-1]) / (F[0] - F[-1]), 3), 'table carries', round(Nmax, 2))
    Fm = F + r.normal(size=len(t)) * 0.06
    Mm = M + r.normal(size=len(t)) * 0.008
    W, H = 1240, 720
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    A = Plot(c, (110, 110, 820, 210), (0, 8), (0, 6))
    G = Plot(c, (110, 426, 820, 210), (0, 8), (0, 0.7))
    for P in (A, G):
        P.span(3, 4.4, AMB, 0.28)
    c.text(24, 50, 'Force at the wrist, in newtons', 33, SENSE, True)
    c.text(24, 392, 'Torque about the wrist, in newton metres', 33, VIO, True)
    c.text(A.X(1.5), 96, 'hangs in the air', 28, GRY, False, 'c')
    c.text(A.X(3.7), 96, 'touches', 28, INK, True, 'c')
    c.text(A.X(6.2), 96, 'head lies on the table', 28, GRY, False, 'c')
    A.axes((), (0, 2, 4, 6))
    G.axes(range(0, 9, 2), (0, 0.2, 0.4, 0.6), 'seconds', fy=lambda v: f'{v:g}')
    A.curve(t, Fm, SENSE, 4)
    G.curve(t, Mm, VIO, 4)
    for y, a, b, col in ((130, '4.9 N', '1.8 N', SENSE), (446, '0.59 Nm', '0 Nm', VIO)):
        c.text(960, y, 'before', 28, GRY)
        c.text(960, y + 42, a, 40, col, True)
        c.text(960, y + 92, 'after', 28, GRY)
        c.text(960, y + 134, b, 40, col, True)
        c.text(960, y + 184, 'change ' + ('3.1 N' if col == SENSE else '0.59 Nm'), 31, INK, True)
    save_png(c, AS + 'A3_part1_topic7_wrist_curves.png')

# FIGURE A3_part1_topic8_position_cloud.png
#        A3, part 1, "Standing still, and the position jumps" | topic A3.8 Absolute position
#        Simulation: 200 positions, least squares with four unknowns. Open sky: 8 satellites. Street: 5 satellites along the street, two of them reach the robot by a detour of 3 to 20 m.
#        only this one: python3 A3/A3_part1_raw_data_figures.py cloud
if do('cloud'):
    OPEN = ([75, 50, 45, 40, 35, 30, 25, 20], [30, 100, 200, 290, 340, 60, 150, 250])
    STREET = ([75, 62, 50, 38, 55], [170, 8, 352, 5, 187])
    r = np.random.default_rng(8)

    def solve(sats, bias, sig, n=200):
        e, a = np.radians(sats[0]), np.radians(sats[1])
        G_ = np.c_[-np.cos(e) * np.sin(a), -np.cos(e) * np.cos(a), -np.sin(e), np.ones(len(e))]
        out = []
        b = np.zeros(len(e))
        for i in range(n):
            if bias is not None and i % 8 == 0:
                b = np.zeros(len(e))
                for j in bias:
                    b[j] = r.uniform(3, 20)
            out.append(np.linalg.lstsq(G_, b + r.normal(size=len(e)) * sig, rcond=None)[0][:3])
        return np.array(out)

    A = solve(OPEN, None, 2.0)
    q95 = np.quantile(np.hypot(A[:, 0], A[:, 1]), 0.95)
    A *= 4.9 / q95  # scaled so that 95% lie within 4.9 m, the value of gps.gov
    B_ = solve(STREET, (0, 4), 2.0 * 4.9 / q95)
    B_ = B_ / 1.0
    print('cloud: open 95% radius', np.quantile(np.hypot(A[:, 0], A[:, 1]), 0.95).round(1), 'street: median', np.median(np.hypot(B_[:, 0], B_[:, 1])).round(0), '95%', np.quantile(np.hypot(B_[:, 0], B_[:, 1]), 0.95).round(0), 'across/along std', B_[:, 0].std().round(1), B_[:, 1].std().round(1))
    W, H = 1240, 640
    c = Cv(W, H)
    S = 4.6
    for i, (n, sub, D) in enumerate((('Under open sky', '200 positions of a receiver at rest', A), ('Between tall buildings', 'the same receiver, also at rest', B_))):
        x = i * 630
        panel(c, x, 610, H, n, sub)
        o = (x + 305, 360)
        k = c.c
        k.save()
        k.rectangle(x + 4, 100, 602, 536)
        k.clip()
        if i:
            for sg in (-1, 1):
                xx = o[0] + sg * 12 * S
                c.rrect(xx if sg > 0 else xx - 190, 104, 190, 540, 6, fill=(0.78, 0.82, 0.85))
        for p in D:
            c.circ(o[0] + p[0] * S, o[1] - p[1] * S, 6, fill=ACT, a=0.55)
        c.circ(*o, 13, fill=SENSE, stroke=WHITE, w=4)
        k.restore()
        c.line([(x + 40, 606), (x + 40 + 20 * S, 606)], INK, 5)
        c.text(x + 40 + 20 * S + 14, 615, '20 m', 28, INK, True)
        if i:
            c.text(x + 500, 170, 'building', 28, GRY, True, 'c')
            c.text(x + 110, 170, 'building', 28, GRY, True, 'c')
    c.circ(330, 598, 10, fill=SENSE)
    c.text(350, 608, 'true place', 28, INK)
    save_png(c, AS + 'A3_part1_topic8_position_cloud.png')
