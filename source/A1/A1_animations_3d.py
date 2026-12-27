import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from mjr import *
from gif import write_gif

G = ROOT + '/animations/'
W = [255] * 3
PB = [241, 244, 246]
which = sys.argv[1:]
s = lambda k, n, ph=0: np.sin(2 * np.pi * (k / n + ph))


def run(name, path, key, v, upd, n=48, w=560, h=480, fov=28, colors=128):
    if which and name not in which:
        return
    r = Robot(path, w, h, 2, key=key, fovy=fov)
    r.view(*v)
    q0 = r.d.qpos.copy()
    fr = []
    for k in range(n):
        r.d.qpos[:] = q0
        upd(r, k, n)
        fr.append(over(r.frame(), PB))
    r.r.close()
    write_gif(fr, G + full_name(name + '.gif'), fps=20, colors=colors)


def arm(r, k, n):
    q = r.d.qpos
    q[0] += 0.7 * s(k, n)
    q[1] += 0.25 * s(k, n, 0.25) - 0.1
    q[2] += 0.35 * s(k, n, 0.1)
    q[4] += 0.5 * s(k, n)
    q[5] += 0.8 * s(k, n, 0.3)


# FIGURE A1_slide14_topic1_t_arm.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
run('t_arm', 'universal_robots_ur5e/ur5e.xml', 0, ([0.05, 0.08, 0.42], 2.35, 130, -12), arm)


def quad(r, k, n):
    q = r.d.qpos
    for leg, ph in (('LF', 0), ('RH', 0), ('RF', 0.5), ('LH', 0.5)):
        a = 2 * k / n + ph
        sw = np.sin(2 * np.pi * a)
        lift = max(0, np.cos(2 * np.pi * a))
        f = 1 if leg[1] == 'F' else -1
        q[r.jq(leg + '_HFE')] += -0.22 * sw + f * 0.25 * lift
        q[r.jq(leg + '_KFE')] += -f * 0.55 * lift
    q[2] += 0.008 * s(2 * k, n)


def quadinit(r):
    pass


# FIGURE A1_slide14_topic1_t_quad.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
run('t_quad', 'anybotics_anymal_c/anymal_c.xml', 0, ([0, 0, 0.36], 2.55, 140, -14), quad)


def hum(r, k, n):
    q = r.d.qpos
    J = r.jq
    for sd, ph in (('left', 0), ('right', 0.5)):
        a = np.sin(2 * np.pi * (k / n + ph))
        l = max(0, a)
        q[J(sd + '_hip_pitch_joint')] -= 0.62 * l
        q[J(sd + '_knee_joint')] += 1.05 * l
        q[J(sd + '_ankle_pitch_joint')] -= 0.40 * l
        q[J(sd + '_shoulder_pitch_joint')] += 0.45 * a
        q[J(sd + '_elbow_joint')] -= 0.35
    q[J('waist_yaw_joint')] += 0.12 * s(k, n)


# FIGURE A1_slide14_topic1_t_hum.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
run('t_hum', 'unitree_g1/g1.xml', 0, ([0, 0, 0.76], 3.35, 150, -7), hum)


def drone(r, k, n):
    q = r.d.qpos
    q[2] = 0.1 + 0.05 * s(k, n)
    q[1] = 0.10 * s(k, n, 0.25)
    a = 0.18 * s(k, n)
    q[3:7] = [np.cos(a / 2), np.sin(a / 2), 0, 0]


# FIGURE A1_slide14_topic1_t_drone.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
run('t_drone', 'skydio_x2/x2.xml', 0, ([0, 0, 0.06], 2.05, 140, -28), drone)


def tia(r, k, n):
    q = r.d.qpos
    J = r.jq
    q[J('torso_lift_joint')] += 0.12 + 0.10 * s(k, n)
    q[J('arm_1_joint')] += 0.5 + 0.5 * s(k, n, 0.2)
    q[J('arm_2_joint')] += 0.3 * s(k, n)
    q[J('arm_4_joint')] += 0.5 + 0.4 * s(k, n, 0.4)
    q[J('head_1_joint')] = 0.4 * s(k, n, 0.1)


# FIGURE A1_slide14_topic1_t_mm.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
run('t_mm', 'pal_tiago/tiago.xml', 0, ([0.1, 0, 0.62], 3.25, 140, -10), tia)


def hand(r, k, n):
    q = r.d.qpos
    J = r.jq
    c = 0.5 * (1 - np.cos(2 * np.pi * k / n))
    for i, f in enumerate(('FF', 'MF', 'RF', 'LF')):
        ph = np.clip(1.5 * c - 0.12 * i, 0, 1)
        for j, g in ((3, 1.35), (2, 1.5), (1, 1.2)):
            q[J(f'rh_{f}J{j}')] = g * ph
    q[J('rh_THJ4')] = 1.0 * c
    q[J('rh_THJ2')] = 0.35 * c
    q[J('rh_THJ1')] = 0.7 * c


# FIGURE A1_slide14_topic1_t_hand.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
run('t_hand', 'shadow_hand/right_hand.xml', None, ([0.30, 0, 0.02], 0.98, 140, -38), hand)

# FIGURE A1_slide14_topic1_t_wheel.gif
#        A1, slide 14 "The body decides what a robot can do" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.2 (page 5)
#        only this one: python3 A1/A1_animations_3d.py t_wheel
if not which or 't_wheel' in which:
    import A1_turtlebot_model as tb3

    r = tb3.robot(560, 480, 2, 24)
    fr = []
    for k in range(60):
        r.view([0, 0, 0.085], 0.68, 215 + 6 * k, -18)
        fr.append(over(r.frame(), PB))
    r.r.close()
    write_gif(fr, G + 'A1_slide14_topic1_t_wheel.gif', fps=20, colors=128)

# FIGURE A1_slide20_topic2_tb3_explode.gif
#        A1, slide 20 "One kilogram of robot, with every part a big one has" | topic A1.2 Sense, think, act
#        only this one: python3 A1/A1_animations_3d.py tb3x
if 'tb3x' in which:
    import A1_turtlebot_model as tb3

    r = tb3.robot(760, 900, 2, 24)
    fr = []
    ease = lambda x: x * x * (3 - 2 * x)
    N = 40
    seq = [1] * 26 + [1 - ease(i / N) for i in range(N)] + [0] * 14 + [ease(i / N) for i in range(N)]
    for i, t in enumerate(seq):
        tb3.explode(r, t)
        r.view([0, 0, 0.09 + 0.105 * t], 0.70 + 0.40 * t, 215 + 3 * i * 1.0, -16)
        fr.append(over(r.frame(), W))
    r.r.close()
    write_gif(fr, G + 'A1_slide20_topic2_tb3_explode.gif', fps=20, colors=160)

# FIGURE A1_slide48_topic5_vac_explode.gif
#        A1, slide 48 "Worked example: a robot vacuum" | topic A1.5 Teardown
#        only this one: python3 A1/A1_animations_3d.py vacx
if 'vacx' in which:
    import A1_robot_vacuum_model as vac

    r = vac.robot(900, 860, 2, 22)
    fr = []
    ease = lambda x: x * x * (3 - 2 * x)
    N = 40
    seq = [1] * 30 + [1 - ease(i / N) for i in range(N)] + [0] * 16 + [ease(i / N) for i in range(N)]
    for i, t in enumerate(seq):
        vac.explode(r, t)
        r.view([0.0, 0, 0.045 + 0.105 * t], 1.12 + 0.62 * t, 145 + 25 * np.sin(2 * np.pi * i / len(seq)), -22)
        fr.append(over(r.frame(), W))
    r.r.close()
    write_gif(fr, G + 'A1_slide48_topic5_vac_explode.gif', fps=20, colors=160)
