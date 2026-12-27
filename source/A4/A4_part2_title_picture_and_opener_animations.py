import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *
from A4_part1_title_picture_and_opener_animations import glow, ext, circ, T_, O_, GR, A_, DK

SP = mujoco.mjtGeom.mjGEOM_SPHERE
CY = mujoco.mjtGeom.mjGEOM_CYLINDER
CA = mujoco.mjtGeom.mjGEOM_CAPSULE
do = do_(sys.argv[1:])
V_ = (0.60, 0.55, 0.92)
Q = mujoco.mjtGeom
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
SH = MEN + 'shadow_hand/right_hand.xml'


def shspec():
    sp = mujoco.MjSpec.from_file(SH)
    return sp


import xml.etree.ElementTree as ET


def keys(m=None):
    return {k.get('name'): np.array(k.get('qpos').split(), float) for k in ET.parse(MEN + 'shadow_hand/keyframes.xml').getroot().iter('key')}


def light(m):
    for i in range(m.nmat):
        if m.mat_rgba[i, :3].max() < 0.4:
            m.mat_rgba[i, :3] = (0.42, 0.48, 0.55)


def pads(m, col=(0.10, 0.68, 0.70)):
    for f in ('th', 'ff', 'mf', 'rf', 'lf'):
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f'rh_{f}distal')
        for i in range(m.ngeom):
            if m.geom_bodyid[i] == b and m.geom_group[i] <= 2:
                m.geom_matid[i] = -1
                m.geom_rgba[i] = (*col, 1)


def egg(sp, name='egg'):
    import trimesh

    e = trimesh.creation.icosphere(subdivisions=4, radius=1.0)
    v = e.vertices.copy()
    z = v[:, 2]
    r = 0.0215 * (1 - 0.13 * z)
    v[:, 0] *= r
    v[:, 1] *= r
    v[:, 2] *= 0.029
    e.vertices = v
    mesh(sp, name, e)
    b = sp.worldbody.add_body(name=name)
    g(b, meshname=name, rgba=(0.96, 0.87, 0.76, 1))
    return b


def tipsof(m, d):
    return {f: d.xpos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f'rh_{f}distal')].copy() for f in ('th', 'ff', 'mf', 'rf')}


# FIGURE A4_part2_title_picture.jpg
#        A4, part 2, slide 1 "Strong and gentle" | Title picture
# FIGURE A4_part2_slide04_topic5_opener.gif
#        A4, part 2, slide 4 "Can a motor feel?" | topic A4.5 Joints that feel
# FIGURE A4_part2_slide11_topic6_opener.gif
#        A4, part 2, slide 11 "What if the muscle has no motor?" | topic A4.6 Oil, air and rubber
# FIGURE A4_part2_slide19_topic7_opener.gif
#        A4, part 2, slide 19 "How does a robot hold an egg?" | topic A4.7 Grippers and hands
if __name__ == '__main__':
    if do('test'):
        sp = shspec()
        egg(sp)
        R = Robot(spec=sp, w=700, h=700, ss=1, fovy=28, amb=0.45)
        m, d = R.m, R.d
        light(m)
        pads(m)
        K = keys()
        n = 24
        ims = []
        d.qpos[:n] = K['grasp sphere']
        mujoco.mj_forward(m, d)
        mid = np.array([0.352, -0.016, -0.004])
        setb(R, 'egg', mid, rx(0.25) @ ry(0.35))
        for az, el in ((200, -18), (215, -28), (235, -14), (250, -30), (265, -20), (290, -24)):
            R.view(mid + [-0.045, 0, -0.01], 0.50, az, el)
            ims.append(over(R.frame(), DKB))
        cv2.imwrite('/tmp/robotics/A4/b.jpg', np.vstack([np.hstack(ims[i : i + 3]) for i in (0, 3)])[..., ::-1][::2, ::2])
    if do('hero'):
        W, H = 2000, 1125
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        c0 = np.array([15, 23, 31.0])
        c1 = np.array([44, 60, 74.0])
        dd = np.clip(1 - np.hypot((xx - 1330) / 1000, (yy - 560) / 700), 0, 1)[..., None]
        bg = c0 + (c1 - c0) * dd
        sp = shspec()
        egg(sp)
        R = Robot(spec=sp, w=1300, h=1125, ss=2, fovy=28, amb=0.40)
        m, d = R.m, R.d
        light(m)
        pads(m)
        d.qpos[:24] = keys()['grasp sphere']
        mujoco.mj_forward(m, d)
        mid = np.array([0.352, -0.016, -0.004])
        setb(R, 'egg', mid, rx(0.25) @ ry(0.35))
        R.view(mid + [-0.070, 0, -0.012], 0.455, 250, -25)
        f = R.frame().astype(np.float32)
        al = f[..., 3:] / 255
        ox = 880
        f = f[:, :1120]
        al = al[:, :1120]
        sub = bg[:, ox:]
        sub[:] = sub * (1 - al) + f[..., :3] * al
        a = np.clip(bg, 0, 255).astype(np.uint8)
        cv2.imwrite(AS + 'A4_part2_title_picture.jpg', a[..., ::-1], [1, 93])
        cv2.imwrite('/tmp/robotics/A4/b.jpg', cv2.resize(a[..., ::-1], (1000, 562)))
    if do('o5'):
        sp = mujoco.MjSpec.from_file(MEN + 'unitree_go2/go2.xml')
        R = Robot(spec=sp, w=800, h=800, ss=2, key=0, fovy=28, amb=0.5)
        m, d = R.m, R.d
        q0 = d.qpos.copy()
        R.view([0, 0, 0.42], 2.55, 118, -8)
        feet = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, n) for n in ('FL', 'FR', 'RL', 'RR')]
        mujoco.mj_forward(m, d)
        f0 = [d.geom_xpos[i].copy() for i in feet]
        J = np.zeros((3, m.nv))
        zz = q0[2]
        N = 66
        fr = []

        def prof(u):
            # u 0..1 : stand, crouch, push, fly, land, stand -> body height, foot height, pitch
            lo = zz - 0.11
            hi = zz + 0.07
            if u < 0.12:
                return zz, 0, 0
            if u < 0.30:
                return zz + (lo - zz) * ease((u - 0.12) / 0.18), 0, 0
            if u < 0.38:
                x = (u - 0.30) / 0.08
                return lo + (hi - lo) * x * x, 0, -0.05 * x
            if u < 0.66:
                x = (u - 0.38) / 0.28
                h = 4 * 0.30 * x * (1 - x)
                return hi + h, h + 0.10 * s_(pi * x), -0.05 + 0.10 * x
            if u < 0.74:
                x = (u - 0.66) / 0.08
                return hi + (lo + 0.02 - hi) * (1 - (1 - x) ** 2), 0, 0.05 * (1 - x)
            return lo + 0.02 + (zz - lo - 0.02) * ease((u - 0.74) / 0.2), 0, 0

        for k in range(N):
            z, fz, pit = prof(k / N)
            d.qpos[:] = q0
            d.qpos[2] = z
            d.qpos[3:7] = quat(ry(pit))
            for _ in range(16):
                mujoco.mj_forward(m, d)
                for gi, t in zip(feet, f0):
                    mujoco.mj_jacGeom(m, d, J, None, gi)
                    b = m.geom_bodyid[gi]
                    bs = [b, m.body_parentid[b], m.body_parentid[m.body_parentid[b]]]
                    ja = [m.jnt_dofadr[j] for j in range(1, 13) if m.jnt_bodyid[j] in bs]
                    Ja = J[:, ja]
                    e = t + np.array([0, 0, fz]) - d.geom_xpos[gi]
                    dq = np.linalg.lstsq(Ja.T @ Ja + 1e-4 * np.eye(3), Ja.T @ e, rcond=None)[0]
                    d.qpos[[x + 1 for x in ja]] += np.clip(dq, -0.4, 0.4)
            im = over(R.frame(), DKB)
            c = from_arr(im)
            fr.append(c.arr())
        # shadow line on the ground: a flat ellipse whose size follows the height
        P = Cam([0, 0, 0.42], 2.55, 118, -8, 28, 800, 800)
        out = []
        for k, f in enumerate(fr):
            z, fz, _ = prof(k / N)
            s = 1 - 0.9 * fz
            pts = [P((0.42 * s * c_(a), 0.17 * s * s_(a), 0.0)) for a in np.linspace(0, 2 * pi, 60)]
            c = Cv(800, 800, DK)
            poly(c, pts, (0.07, 0.10, 0.13), 0.9)
            b = c.arr().astype(np.float32)
            m_ = (np.abs(f.astype(np.int16) - np.array(DKB)).max(-1) > 3)[..., None]
            out.append(np.where(m_, f, b).astype(np.uint8))
        write_gif(out, GIF + 'A4_part2_slide04_topic5_opener.gif', 20, 128)
        cv2.imwrite('/tmp/robotics/A4/b.jpg', np.hstack([out[i] for i in (0, 18, 26, 34, 50)])[..., ::-1][::2, ::2])
        R.r.close()
    if do('o6'):
        sp = mujoco.MjSpec()
        n = 44
        for i in range(n):
            r = 0.052 * (1 - 0.72 * i / n)
            b = sp.worldbody.add_body(name=f's{i}')
            g(b, SP, (r, 0, 0), rgba=(0.06 + 0.25 * i / n, 0.62 + 0.12 * i / n, 0.64 + 0.10 * i / n, 1))
            if i % 2 == 0 and i > 3:
                g(b, Q.mjGEOM_ELLIPSOID, (r * 0.42, r * 0.42, r * 0.22), (-r * 0.93, 0, 0), (0.98, 0.80, 0.52, 1), quat=[c_(pi / 4), 0, s_(pi / 4), 0])
        b = sp.worldbody.add_body(name='base')
        g(b, CY, (0.075, 0.03, 0), (0, 0, -0.02), (0.30, 0.36, 0.42, 1))
        b = sp.worldbody.add_body(name='ball')
        g(b, SP, (0.060, 0, 0), rgba=(0.95, 0.45, 0.28, 1))
        R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.5)
        N = 70
        fr = []
        ds = 0.0225

        def curve(u):
            k_ = 0.5 - 0.5 * c_(2 * pi * u)
            P = []
            th = 0.0
            ph = 0
            p = np.array([0, 0, 0.02])
            for i in range(n):
                x = i / n
                kap = (1 - k_) * (1.6 * s_(2 * pi * u * 1 + 3.2 * x) + 0.45) + k_ * (-0.6 + 11.5 * max(0, x - 0.30) ** 1.0 * 1.0 if x > 0.30 else -1.2)
                th += kap * ds * 3.0
                w = 0.12 * s_(2 * pi * u + 2 * x)
                dirn = np.array([s_(th), w * 0.5, c_(th)])
                dirn /= np.linalg.norm(dirn)
                P.append((p.copy(), dirn))
                p = p + dirn * ds * (1 - 0.35 * x)
            return P

        for k in range(N):
            P = curve(k / N)
            for i, (p, t) in enumerate(P):
                z = t
                y = np.array([0, 1.0, 0])
                y = y - z * (y @ z)
                y /= np.linalg.norm(y)
                x = np.cross(y, z)
                setb(R, f's{i}', p, np.stack([-x, -y, z], 1) @ np.eye(3))
            setb(R, 'ball', (0, 0, -5), np.eye(3))
            R.view([0.10, 0, 0.36], 2.05, 90 + 14 * s_(2 * pi * k / N), -8)
            fr.append(over(R.frame(), DKB))
        write_gif(fr, GIF + 'A4_part2_slide11_topic6_opener.gif', 16, 128)
        cv2.imwrite('/tmp/robotics/A4/b.jpg', np.hstack([fr[i] for i in (0, 14, 28, 42, 56)])[..., ::-1][::2, ::2])
        R.r.close()
    if do('o7'):
        sp = shspec()
        fb = [b for b in sp.bodies if b.name == 'rh_forearm'][0]
        q = np.array(fb.quat)
        q /= np.linalg.norm(q)
        M = np.zeros(9)
        mujoco.mju_quat2Mat(M, q)
        fb.quat = quat(ry(-pi / 2) @ M.reshape(3, 3))
        R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.5)
        m, d = R.m, R.d
        light(m)
        pads(m)
        K = keys()
        seq = ['paper', 'rock', 'paper', 'scissors']
        hold, mv = 9, 8
        fr = []
        fix = lambda q: q
        Ks = [K[k].copy() for k in seq]
        R.view([0, 0, 0.30], 0.72, 200, -6)
        for a in range(4):
            for j in range(hold + mv):
                z = ease((j - hold) / mv)
                d.qpos[:24] = Ks[a] * (1 - z) + Ks[(a + 1) % 4] * z
                f = R.frame()
                f[..., 3] = (f[..., 3] * np.clip((795 - np.arange(800)) / 170, 0, 1)[:, None]).astype(np.uint8)
                fr.append(over(f, DKB))
        write_gif(fr, GIF + 'A4_part2_slide19_topic7_opener.gif', 14, 128)
        cv2.imwrite('/tmp/robotics/A4/b.jpg', np.hstack([fr[i] for i in (0, 13, 18, 40, 56)])[..., ::-1][::2, ::2])
        R.r.close()
