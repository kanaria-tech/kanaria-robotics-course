import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json, glob

do = do_(sys.argv[1:])
JP = ROOT + '/A4/A4_part1_chart_data.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
R, K, V, Jr, Cth, Rth = 1.2, 0.05, 24.0, 5e-5, 5.0, 5.2
if do('ch'):
    w0 = V / K
    rpm = np.linspace(0, w0 * 60 / 2 / pi, 61)
    w = rpm * 2 * pi / 60
    T = K * (V - K * w) / R
    P = T * w
    I = T / K
    eff = np.where(I > 0, P / (V * I + 1e-9), 0)
    J['ts'] = dict(rpm=rpm.round().tolist(), T=T.round(3).tolist(), P=P.round(1).tolist())
    print('no load rpm', rpm[-1], 'stall', T[0], 'stall A', V / R, 'P max', P.max(), 'at rpm', rpm[P.argmax()], 'heat at stall', (V / R) ** 2 * R)
    # with gears: wheel speed (m/s) against force per wheel (N), r=.1, eta .8
    J['gear'] = {}
    vs = np.linspace(0, 3.2, 65)
    for G in (10, 20, 30, 60, 100):
        F = np.clip(K * (V - K * G * vs / 0.1) / R * G * 0.8 / 0.1, 0, None)
        J['gear'][G] = [None if f <= 0 else round(f, 1) for f in F]
    J['gv'] = vs.round(3).tolist()
    # heating
    t = np.arange(0, 60.1, 0.5)
    J['heat'] = dict(t=t.tolist())
    for I in (2, 4, 6, 10):
        Tq = 25 + I * I * R * Rth * (1 - np.exp(-t / (Rth * Cth)))
        J['heat'][str(I)] = np.minimum(Tq, 200).round(1).tolist()
        print(
            'I',
            I,
            'torque',
            K * I,
            'heat W',
            I * I * R,
            'final',
            25 + I * I * R * Rth,
            'time to 125',
            -Rth * Cth * math.log(1 - 100 / (I * I * R * Rth)) if I * I * R * Rth > 100 else None,
        )
    # six-step against FOC : torque with sinusoidal back-emf, currents constant in 60 degree blocks
    a = np.linspace(0, 360, 181)
    e = [np.cos(np.radians(a - 120 * i)) for i in range(3)]
    q = []
    for x in a:
        em = [c_(math.radians(x - 120 * i)) for i in range(3)]
        o = np.argsort(em)
        q.append(em[o[2]] - em[o[0]])
    q = np.array(q)
    J['ripple'] = dict(a=a.tolist(), six=(q / q.max() * 100).round(2).tolist(), foc=(np.full(len(a), q.mean() / q.max() * 100)).round(2).tolist())
    print('six step ripple min/max', q.min() / q.max(), 'mean', q.mean() / q.max())
    # sizing numbers
    m, al, r = 40, math.radians(12), 0.1
    F = m * 9.81 * s_(al)
    tw = F * r / 2
    print('force', F, 'torque per wheel', tw, 'flat? wheel rad/s at 1 m/s', 1 / r, 'power per wheel', tw / r)
    for G in (10, 15, 20, 27, 30, 40, 43, 60, 100):
        I = tw / (G * 0.8) / K
        print(
            'G',
            G,
            'motor torque',
            round(tw / (G * 0.8), 3),
            'I',
            round(I, 2),
            'heat',
            round(I * I * R, 1),
            'end temp',
            round(25 + I * I * R * Rth),
            'top speed on ramp',
            round((V - I * R) / K / G * r, 2),
            'flat',
            round(V / K / G * r, 2),
            'reflected inertia',
            Jr * G * G,
            'as mass per wheel kg',
            round(Jr * G * G / r**2, 1),
        )
    print('G min for 4 A', tw / 0.8 / K / 4, 'G max for 1 m/s flat', V / K * r, 'on ramp: solve')
    G = [g for g in np.arange(20, 60, 0.1) if (V - tw / (g * 0.8) / K * R) / K / g * r >= 1]
    print('ramp max G', max(G))

# FIGURE A4_part1_slide38_simulation_ex1.gif
#        A4, part 1, slide 55 "Two runs: gear 10 and gear 30" | Exercise
#        only this one: python3 A4/A4_part1_pictures_chart_data_and_recording.py ex
if do('ex'):
    from gif import write_gif

    fr = []

    def sc(d, k, t, col, ke, msg):
        a = cv2.imread(f'{ROOT}/A4/{d}/{k:03d}.jpg')[..., ::-1]
        s = cv2.resize(a[255:655], (1000, 250), interpolation=cv2.INTER_AREA)
        b = cv2.resize(a[4:224, 4:842], (490, 130), interpolation=cv2.INTER_AREA)
        s = np.ascontiguousarray(s)
        c = from_arr(s)
        c.rrect(14, 12, 175, 52, 10, fill=col)
        c.text(101, 48, t, 32, WHITE, True, 'c')
        (c.rrect(204, 12, 360, 52, 10, fill=WHITE, stroke=col, lw=4), c.text(384, 48, msg, 30, col, True, 'c')) if k >= ke else 0
        return c.arr(), b

    for k in range(56):
        s1, b1 = sc('rec1a', k, 'GEAR = 10', ACT, 40, 'too hot after 5.5 seconds')
        s2, b2 = sc('rec1b', k, 'GEAR = 30', SENSE, 42, 'at the top after 5.9 seconds')
        o = np.full((590, 1000, 3), 255, np.uint8)
        o[:222] = s1[:222]
        o[230:452] = s2[:222]
        o[460:590, :490] = b1
        o[460:590, 510:] = b2
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[43]] * 14 + fr], GIF + 'A4_part1_slide38_simulation_ex1.gif', 7, 160)
json.dump(J, open(JP, 'w'), default=float)

# FIGURE A4_part1_slide06_topic1_brush.gif
#        A4, part 1, slide 11 "The brushes turn the current round" | A4.1 Motors
# FIGURE A4_part1_slide10_topic1_bldc.gif
#        A4, part 1, slide 17 "The field runs ahead of the magnet" | A4.1 Motors
# FIGURE A4_part1_slide11_topic1_step.gif
#        A4, part 1, slide 18 "The stepper counts its steps" | A4.1 Motors
# FIGURE A4_part1_slide16_topic2_hb.gif
#        A4, part 1, slide 23 "Four switches turn the current round" | A4.2 Drivers
# FIGURE A4_part1_slide17_topic2_pwm.gif
#        A4, part 1, slides 24, 78 "Short pulses act like a lower voltage" | A4.2 Drivers
# FIGURE A4_part1_slide20_topic2_foc.gif
#        A4, part 1, slide 27 "FOC: look from the magnet" | A4.2 Drivers
# FIGURE A4_part1_slide12_topic1_act.png
#        A4, part 1, slide 19 "A servo is a team in one box" | A4.1 Motors ; A4, part 2, slide 6 "Big motor, small gear" | topic A4.5 Joints that feel | book: Figure 6.5 (page 84)
# FIGURE A4_part1_slide05_topic1_fbi.png
#        A4, part 1, slide 8 "A magnetic field pushes a wire with current" | A4.1 Motors
# FIGURE A4_part1_slide33_topic4_ramp.png
#        A4, part 1, slides 6, 44 "The robot of today has a hill to climb" | Opening
# FIGURE A4_part1_slide34_topic4_window.png
#        A4, part 1, slide 46 "The window for the gear: 26 to 42" | A4.4 Choosing a motor
#        only this one: python3 A4/A4_part1_pictures_chart_data_and_recording.py png
if do('png'):
    from A4_part1_title_picture_and_opener_animations import actuator, pose
    from room import *
    from A4_shared_gear_shapes import *

    sp = mujoco.MjSpec()
    B, sc = actuator(sp)
    RR = Robot(spec=sp, w=1500, h=760, ss=2, fovy=22, amb=0.5)
    pose(RR, 0.35, 1.0, sc)
    v = ([0.030, 0, 0], 1.05, 68, -14)
    RR.view(*v)
    im = RR.frame()
    im = trim(im)
    save(im, AS + 'A4_part1_slide12_topic1_act.png')
    print('act', im.shape)
    RR.r.close()
    c = Cv(1240, 560)
    c.rrect(1, 1, 1238, 558, 18, fill=LT)
    c.rrect(60, 110, 230, 320, 12, fill=(0.85, 0.33, 0.25))
    c.rrect(950, 110, 230, 320, 12, fill=(0.30, 0.42, 0.62))
    c.text(175, 300, 'N', 90, WHITE, True, 'c')
    c.text(1065, 300, 'S', 90, WHITE, True, 'c')
    for i in range(5):
        y = 150 + i * 60
        c.arrow(300, y, 940, y, (0.70, 0.75, 0.79), 4, 18)
    o = (620, 300)
    c.circ(*o, 58, fill=(0.80, 0.47, 0.22))
    c.circ(*o, 17, fill=WHITE)
    c.arrow(620, 232, 620, 40, ACT, 16, 46)
    c.text(652, 92, 'force F', 44, ACT, True)
    c.rrect(432, 416, 376, 74, 8, fill=LT)
    c.text(620, 442, 'wire, seen from its end', 31, INK, True, 'c')
    c.text(620, 478, 'the current comes towards you', 29, GRY, False, 'c')
    c.text(310, 130, 'magnetic field B', 33, GRY, True)
    c.text(24, 528, 'No current, no force. Turn the current round, and the force turns round too.', 32, INK, True)
    a = c.arr()
    cv2.imwrite(AS + 'A4_part1_slide05_topic1_fbi.png', a[..., ::-1])
    # ramp with forces
    c = Cv(1240, 600)
    c.rrect(1, 1, 1238, 598, 18, fill=LT)
    al = math.radians(12)
    A = (60, 500)
    e = lambda s, h: (A[0] + s * c_(al) - h * s_(al), A[1] - s * s_(al) - h * c_(al))
    poly(c, [A, e(1120, 0), (e(1120, 0)[0], 500)], (0.78, 0.82, 0.85))
    arc(c, A, 230, 0, al, GRY, 5)
    c.text(310, 486, '12°', 38, INK, True)
    s = 470
    poly(c, [e(s - 50, 60), e(s + 230, 60), e(s + 230, 130), e(s - 50, 130)], SENSE)
    poly(c, [e(s - 5, 134), e(s + 185, 134), e(s + 185, 215), e(s - 5, 215)], (0.75, 0.45, 0.20))
    [(c.circ(*e(s + q, 42), 42, fill=INK), c.circ(*e(s + q, 42), 26, fill=GRY)) for q in (0, 180)]
    g0 = e(s + 90, 125)
    c.arrow(*g0, g0[0], g0[1] + 330 * 0.62, INK, 9, 28)
    c.text(g0[0] + 20, g0[1] + 200, 'weight 392 N', 34, INK, True)
    d = e(s - 50 - 150, 95)
    c.arrow(*e(s - 60, 95), *d, ACT, 12, 32)
    c.text(d[0] - 130, d[1] - 70, '82 N', 46, ACT, True)
    c.text(d[0] - 130, d[1] - 32, 'down the ramp', 30, GRY)
    c.text(24, 50, 'Robot 20 kg, load 20 kg', 36, INK, True)
    u = e(s + 240, 95)
    c.arrow(*u, *e(s + 390, 95), SENSE, 12, 32)
    c.text(e(s + 400, 130)[0] - 60, e(s + 400, 130)[1] - 14, '1 m/s', 42, SENSE, True)
    a = c.arr()
    cv2.imwrite(AS + 'A4_part1_slide33_topic4_ramp.png', a[..., ::-1])
    # gear window
    c = Cv(1240, 300)
    c.rrect(1, 1, 1238, 298, 18, fill=LT)
    X = lambda G: 60 + 1120 * (math.log10(G) - 1) / (math.log10(100) - 1)
    c.rrect(X(10), 110, X(26) - X(10), 76, 4, fill=ACT)
    c.rrect(X(26), 110, X(42) - X(26), 76, 4, fill=GRN)
    c.rrect(X(42), 110, X(100) - X(42), 76, 4, fill=GRY)
    c.text((X(10) + X(26)) / 2, 160, 'too hot', 40, WHITE, True, 'c')
    c.text((X(26) + X(42)) / 2, 160, 'good', 40, WHITE, True, 'c')
    c.text((X(42) + X(100)) / 2, 160, 'too slow', 40, WHITE, True, 'c')
    for G in (10, 15, 20, 26, 30, 42, 60, 100):
        c.line([(X(G), 190), (X(G), 204)], INK, 4)
        c.text(X(G), 240, str(G), 34 if G in (26, 42) else 30, INK if G in (26, 42) else GRY, G in (26, 42), 'c')
    c.text(60, 62, 'gear ratio, for this motor, this robot and this ramp', 32, INK, True)
    a = c.arr()
    cv2.imwrite(AS + 'A4_part1_slide34_topic4_window.png', a[..., ::-1])
