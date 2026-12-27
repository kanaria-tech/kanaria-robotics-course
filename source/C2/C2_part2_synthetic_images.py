"""A camera looks for a cup on a table. Ways to render the same scene: clean (always the same look), randomised, and two stand-ins
for a photo ('real' = room 1, 'room2' = another table, another wall, light from the other side). No picture here is a real photo.
off: kinds of variety that are switched off in the randomised pictures ('surfaces', 'light', 'things', 'camera', 'sensor')."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

TX, TY = 0.40, 0.28  # the cup stands somewhere within +-TX, +-TY metres


def tex(r, kind, n=128):
    yy, xx = np.mgrid[0:n, 0:n] / n
    a, b = r.uniform(20, 245, 3), r.uniform(20, 245, 3)
    if kind == 'flat':
        t = np.zeros((n, n))
    elif kind == 'grad':
        th = r.uniform(0, 2 * pi)
        t = np.clip((xx - 0.5) * c_(th) + (yy - 0.5) * s_(th) + 0.5, 0, 1)
    elif kind == 'check':
        k = r.integers(2, 9)
        t = (np.floor(xx * k) + np.floor(yy * k)) % 2
    elif kind == 'stripe':
        th = r.uniform(0, pi)
        k = r.uniform(3, 14)
        t = (np.sin((xx * c_(th) + yy * s_(th)) * 2 * pi * k) > 0) * 1.0
    else:
        k = int(r.integers(3, 20))
        t = cv2.resize(r.random((k, k)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)
    return np.clip(a + (b - a) * np.clip(t, 0, 1)[..., None], 0, 255).astype(np.uint8)


def wood(r, n=128):
    yy, xx = np.mgrid[0:n, 0:n] / n
    w = cv2.resize(r.random((6, 3)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)
    t = 0.5 + 0.5 * np.sin(2 * pi * (yy * 7 + w * 2.2))
    t = 0.55 * t + 0.45 * cv2.resize(r.random((n, 6)).astype(np.float32), (n, n), interpolation=cv2.INTER_LINEAR)
    return np.clip(np.array([150, 102, 62]) + (np.array([205, 158, 108]) - np.array([150, 102, 62])) * t[..., None], 0, 255).astype(np.uint8)


def cloth(r, n=128):
    yy, xx = np.mgrid[0:n, 0:n]
    t = ((xx // 8 + yy // 8) % 2) * 0.35 + ((xx % 32) < 3) * 0.5
    return np.clip(np.array([92, 104, 118]) + t[..., None] * 70, 0, 255).astype(np.uint8)


class Scene:
    def __init__(s, w=64, h=64, ss=2):
        sp = mujoco.MjSpec()
        b = sp.worldbody
        for nm in ('table', 'wall'):
            t = sp.add_texture()
            t.name = nm
            t.type = mujoco.mjtTexture.mjTEXTURE_2D
            t.width = t.height = 128
            t.nchannel = 3
            t.data = np.full(128 * 128 * 3, 200, np.uint8).tobytes()
            m = sp.add_material()
            m.name = nm
            m.textures[mujoco.mjtTextureRole.mjTEXROLE_RGB] = nm
            m.texuniform = False
            m.specular = 0.2
            m.shininess = 0.3
        x = g(b, BX, [0.62, 0.46, 0.02], (0, 0, -0.02), (1, 1, 1, 1))
        x.material = 'table'
        x.name = 'table'
        x = g(b, BX, [2.2, 0.02, 1.4], (0, 1.1, 0.3), (1, 1, 1, 1))
        x.material = 'wall'
        x.name = 'wall'
        g(b, BX, [2.2, 2, 0.01], (0, 0, -0.75), (0.45, 0.45, 0.45, 1)).name = 'floor'
        mesh(sp, 'cup', cup_mesh())
        c = b.add_body(name='cup', mocap=True)
        g(c, meshname='cup', rgba=(0.90, 0.34, 0.16, 1)).name = 'cup'
        for i, (t, sz) in enumerate(
            ((BX, [0.05, 0.04, 0.05]), (CY, [0.035, 0.07, 0]), (SP, [0.045, 0, 0]), (BX, [0.09, 0.065, 0.012]), (CY, [0.05, 0.02, 0]), (BX, [0.03, 0.03, 0.09]))
        ):
            q = b.add_body(name=f'd{i}', mocap=True)
            g(q, t, sz, (0, 0, sz[2] if t == BX else sz[1] if t == CY else sz[0]), (0.5, 0.5, 0.5, 1)).name = f'd{i}'
        s.R = Robot(spec=sp, w=w, h=h, ss=ss, fovy=38, amb=0.4)
        s.m, s.d = s.R.m, s.R.d
        m = s.m
        if w <= 96:
            m.vis.quality.shadowsize = 1024
            s.R.r.close()
            s.R.r = mujoco.Renderer(m, h * ss, w * ss)
        s.w, s.h, s.ss = w, h, ss
        m.light_castshadow[:] = 0
        m.light_castshadow[0] = 1
        s.gid = lambda n: mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, n)
        s.mo = [m.body_mocapid[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, n)] for n in ['cup'] + [f'd{i}' for i in range(6)]]
        s.ctx = getattr(s.R.r, '_mjr_context', None) or s.R.r.con

    def settex(s, i, im):
        m = s.m
        a = m.tex_adr[i]
        m.tex_data[a : a + im.size] = im.reshape(-1)
        s.R.r._gl_context.make_current() if s.R.r._gl_context else None
        mujoco.mjr_uploadTexture(m, s.ctx, i)

    def light(s, p, dif, amb):
        m = s.m
        p = np.array(p, float)
        m.light_pos[0] = p
        m.light_dir[0] = -p / np.linalg.norm(p)
        m.light_diffuse[0] = dif
        m.light_ambient[0] = 0
        m.light_diffuse[1] = np.array(dif) * 0.25
        m.vis.headlight.ambient[:] = amb
        m.vis.headlight.diffuse[:] = 0.18

    def sample(s, r, kind, post=True, pos=None, off=()):
        m, d = s.m, s.d
        room2 = kind == 'room2'
        kind = 'real' if room2 else kind
        p = np.array([r.uniform(-TX, TX), r.uniform(-TY, TY)]) if pos is None else np.array(pos)
        d.mocap_pos[s.mo[0]] = [p[0], p[1], 0]
        d.mocap_quat[s.mo[0]] = quat(rz(r.uniform(0, 2 * pi)))
        nd = {'clean': 0, 'random': r.integers(0, 7), 'real': 4}[kind]
        nd = 0 if 'things' in off else nd
        used = [p]
        for i in range(6):
            q = np.array([9.0, 9.0])
            if i < nd or (kind == 'real' and i in (3, 1, 4, 5)):
                for _ in range(20):
                    q = np.array([r.uniform(-0.52, 0.52), r.uniform(-0.38, 0.38)])
                    if all(np.hypot(*(q - u)) > 0.13 for u in used):
                        break
                used.append(q)
                m.geom_rgba[s.gid(f'd{i}')] = [
                    *(
                        r.uniform(0.05, 1, 3)
                        if kind == 'random'
                        else ((0.85, 0.83, 0.78), (0.20, 0.42, 0.62), (0, 0, 0), (0.55, 0.12, 0.14), (0.93, 0.93, 0.90), (0.16, 0.35, 0.22))[i]
                    ),
                    1,
                ]
            d.mocap_pos[s.mo[i + 1]] = [q[0], q[1], 0 if q[0] < 5 else -5]
            d.mocap_quat[s.mo[i + 1]] = quat(rz(r.uniform(0, pi)))
        cam = np.array([0, -1.18, 0.95])
        look = np.array([0, 0.02, 0.0])
        fov = 38.0
        if kind == 'clean':
            s.settex(0, np.full((128, 128, 3), (196, 150, 100), np.uint8))
            s.settex(1, np.full((128, 128, 3), (214, 222, 228), np.uint8))
            s.light((-0.8, -1.2, 2.2), [0.55] * 3, [0.42] * 3)
            m.geom_rgba[s.gid('cup')] = (0.90, 0.34, 0.16, 1)
        elif kind == 'random':
            K = ('flat', 'grad', 'check', 'stripe', 'noise')
            s.settex(0, tex(r, K[r.integers(5)]))
            s.settex(1, tex(r, K[r.integers(5)]))
            th = r.uniform(0, 2 * pi)
            e = r.uniform(0.5, 1.4)
            s.light(
                (2 * c_(th) * c_(e), 2 * s_(th) * c_(e), 2 * s_(e)),
                r.uniform(0.25, 0.85) * r.uniform(0.75, 1, 3),
                r.uniform(0.18, 0.55) * r.uniform(0.85, 1, 3),
            )
            m.geom_rgba[s.gid('cup')] = [*np.clip(np.array([0.90, 0.34, 0.16]) + r.uniform(-0.12, 0.12, 3), 0, 1), 1]
            dc, dl, df = r.uniform(-0.06, 0.06, 3), r.uniform(-0.035, 0.035, 3), r.uniform(-2.5, 2.5)
            if 'camera' not in off:
                cam, look, fov = cam + dc, look + dl, fov + df
            if 'surfaces' in off:
                s.settex(0, np.full((128, 128, 3), (196, 150, 100), np.uint8))
                s.settex(1, np.full((128, 128, 3), (214, 222, 228), np.uint8))
            if 'light' in off:
                s.light((-0.8, -1.2, 2.2), [0.55] * 3, [0.42] * 3)
        else:
            if room2:  # another table (darker, other grain, turned by 90 degrees), another wall, light from the left
                w2 = wood(np.random.default_rng(17)).transpose(1, 0, 2)
                s.settex(0, np.clip(w2 * np.array([0.62, 0.66, 0.74]), 0, 255).astype(np.uint8).copy())
                s.settex(1, np.clip(cloth(r)[..., ::-1] * 1.25, 0, 255).astype(np.uint8).copy())
                s.light((-1.4 + r.uniform(-0.2, 0.2), -0.55, 1.25), np.array([0.70, 0.76, 0.88]), np.array([0.30, 0.29, 0.27]))
            else:
                s.settex(0, wood(np.random.default_rng(5)))
                s.settex(1, cloth(r))
                s.light((1.5 + r.uniform(-0.2, 0.2), 0.35, 1.05), np.array([0.86, 0.74, 0.55]), np.array([0.24, 0.26, 0.31]))
            m.geom_rgba[s.gid('cup')] = (0.86, 0.38, 0.22, 1)
            cam = cam + np.array([0.045, 0.03, 0.035])
            look = look + np.array([0.02, -0.015, 0])
            fov = 39.5
        v = look - cam
        D = np.linalg.norm(v)
        s.R.view(look, D, math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D)))
        m.vis.global_.fovy = fov
        mujoco.mj_forward(m, d)
        R = s.R
        R.r.update_scene(d, R.cam, R.opt)
        im = R.r.render()
        im = cv2.resize(im, (s.w, s.h), interpolation=cv2.INTER_AREA) if s.ss > 1 else im.copy()
        if post and kind != 'clean' and 'sensor' not in off:
            im = s.post(im, r, kind)
        return im, p

    def post(s, im, r, kind):
        k = s.w / 64 * (0.35 if s.w > 200 else 1)
        f = im.astype(np.float32) / 255
        if kind == 'real':
            f = np.clip(f * np.array([1.08, 1.0, 0.84], np.float32), 0, 1) ** 1.12
            f = cv2.GaussianBlur(f, (0, 0), 0.65 * k)
            yy, xx = np.mgrid[-1 : 1 : s.h * 1j, -1 : 1 : s.w * 1j]
            f *= (1 - 0.22 * (xx**2 + yy**2))[..., None].astype(np.float32)
            sg = 0.022
        else:
            f = np.clip(f * r.uniform(0.8, 1.15, 3).astype(np.float32), 0, 1) ** r.uniform(0.8, 1.25)
            b = r.uniform(0, 0.9) * k
            f = cv2.GaussianBlur(f, (0, 0), b) if b > 0.2 else f
            sg = r.uniform(0, 0.04)
        f = f + r.normal(0, sg, f.shape).astype(np.float32) * (1 if k <= 1 else 0.8)
        im = (np.clip(f, 0, 1) * 255).astype(np.uint8)
        if kind == 'real':
            im = cv2.imdecode(cv2.imencode('.jpg', im, [1, 70])[1], 1)
        return im


if __name__ == '__main__':
    import time

    s = Scene(480, 480, 2)
    r = np.random.default_rng(3)
    A_ = [np.hstack([s.sample(r, k)[0] for _ in range(4)]) for k in ('clean', 'random', 'real')]
    cv2.imwrite('/tmp/robotics/C2/syn.jpg', cv2.resize(np.vstack(A_)[..., ::-1], None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA))
    s = Scene(64, 64, 2)
    t = time.time()
    for i in range(100):
        s.sample(r, 'random')
    print('ms per small picture', (time.time() - t) * 10)
