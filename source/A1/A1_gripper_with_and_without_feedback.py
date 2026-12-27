import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from mjr import *
from gif import write_gif

G = ROOT + '/animations/'
H = MEN + 'franka_emika_panda/'
F = 12.0
MASS = 1.0


def sim(mu, w=560, h=620):
    sp = mujoco.MjSpec.from_file(H + 'hand.xml')
    for a in list(sp.actuators):
        sp.delete(a)
    for e in list(sp.equalities):
        sp.delete(e)
    for t in list(sp.tendons):
        sp.delete(t)
    hb = sp.body('hand')
    hb.pos = [0, 0, 0.182]  # the palm stays 1 cm above the box: only the fingers touch it
    hb.quat = [0, 1, 0, 0]
    hb.gravcomp = 1
    for b in ('left_finger', 'right_finger'):
        sp.body(b).gravcomp = 1
    for n in ('finger_joint1', 'finger_joint2'):  # a hard end stop: with the default the light fingers went through each other
        sp.joint(n).solref_limit = [0.002, 1]
        sp.joint(n).solimp_limit = [0.99, 0.9999, 0.0001, 0.5, 2]
        sp.joint(n).damping = [100, 0, 0]  # N s/m: with 12 N a finger closes with at most 0.12 m/s. Without it the empty hand slams shut
        sp.joint(n).range = [0.0003, 0.04]  # the end stop, 0.3 mm before the two fingers would touch
    j = hb.add_joint(name='lift', type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[0, 0, -1], damping=60)
    a = sp.add_actuator(name='lift', target='lift', trntype=mujoco.mjtTrn.mjTRN_JOINT)
    a.set_to_position(kp=6000, kv=260)
    for n in ('finger_joint1', 'finger_joint2'):
        a = sp.add_actuator(name=n, target=n, trntype=mujoco.mjtTrn.mjTRN_JOINT)
        a.set_to_motor()
    t = sp.worldbody.add_geom(name='table', type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.16, 0.16, 0.015], pos=[0, 0, -0.015], rgba=[0.23, 0.28, 0.33, 1])
    t.group = 0
    b = sp.worldbody.add_body(name='box', pos=[0, 0, 0.055])
    b.add_freejoint()
    g = b.add_geom(name='box', type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.03, 0.032, 0.055], mass=MASS, rgba=[0.95, 0.66, 0.23, 1])
    g.priority = 2
    g.friction = [mu, 0.02, 0.001]
    g.condim = 4
    g.group = 0
    sp.option.timestep = 0.001
    sp.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
    sp.option.impratio = 20
    r = Robot(spec=sp, w=w, h=h, ss=2, fovy=24, amb=0.5)
    r.view([0, 0, 0.165], 1.22, 158, -8)
    m, d = r.m, r.d
    lf, j1, j2 = [r.jq(x) for x in ('lift', 'finger_joint1', 'finger_joint2')]
    d.qpos[j1] = d.qpos[j2] = 0.04
    fr = []
    z, q, deep = [], [], 0.0
    T = 4.6
    for k in range(int(T / 0.001)):
        t = k * 0.001
        grip = min(1, max(0, (t - 0.5) / 0.25))
        up = np.clip((t - 1.1) / 2.0, 0, 1)
        up = up * up * (3 - 2 * up)
        d.ctrl[0] = 0.15 * up
        d.ctrl[1] = d.ctrl[2] = -F * grip if t > 0.5 else 0.5
        mujoco.mj_step(m, d)
        q.append((d.qpos[j1], d.qpos[j2]))
        for c in d.contact[: d.ncon]:  # the two fingers must never go through each other
            if {m.body(m.geom_bodyid[g]).name for g in c.geom} == {'left_finger', 'right_finger'}:
                deep = min(deep, c.dist)
        if k == 1000:  # the fingers press, the hand still waits: the force of each part of the hand on the box
            f = {}
            for i in range(d.ncon):
                g1, g2 = d.contact[i].geom
                if m.geom('box').id in (g1, g2):
                    c = np.zeros(6)
                    mujoco.mj_contactForce(m, d, i, c)
                    part = m.body(m.geom_bodyid[g1 if g2 == m.geom('box').id else g2]).name
                    f[part] = f.get(part, 0) + c[0]
            print('friction %.2f: forces on the box in newtons' % mu, {a: round(float(b), 1) for a, b in f.items()})
        if k % 50 == 0:
            fr.append(over(r.frame(False), [241, 244, 246]))
            z.append((d.body('hand').xpos[2], d.body('box').xpos[2]))
    r.r.close()
    q = np.array(q)
    print('friction %.2f: fingers between %.2f and %.1f mm (allowed: 0 to 40), at the end %.1f mm; finger in finger %.2f mm' % (mu, 1000 * q.min(), 1000 * q.max(), 1000 * q[-1].min(), -1000 * deep))
    assert q.min() > 0 and deep == 0, 'the fingers go through each other'
    return fr, np.array(z)


# FIGURE A1_slide35_topic3_grip_low.gif
#        A1, slide 35 "Contact: the physics changes in an instant" | topic A1.3 Why robots are hard | book: Figure 1.9 (page 12)
# FIGURE A1_slide35_topic3_grip_high.gif
#        A1, slide 35 "Contact: the physics changes in an instant" | topic A1.3 Why robots are hard | book: Figure 1.9 (page 12)
for mu, n in ((0.25, 'low'), (0.60, 'high')):
    fr, z = sim(mu)
    print(mu, 'hand rise %.3f box rise %.3f' % (z[-1, 0] - z[0, 0], z[-1, 1] - z[0, 1]))
    write_gif(fr, G + full_name(f'grip_{n}.gif'), fps=20, colors=128, hold_last=8)
    cv2.imwrite(f'/tmp/robotics/A1/g_{n}.png', np.hstack([cv2.resize(fr[i], (280, 310)) for i in (0, 18, 40, 60, 90)])[..., ::-1])
print('need mu >=', MASS * 9.81 / (2 * F))
