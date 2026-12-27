import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import sys
from mjr import *
from gif import write_gif
from cv import *
import trimesh, math
from trimesh import creation as TC
from scipy.spatial.transform import Rotation as Rot
from mod import mod, tmp

OUT = f'{ROOT}/{mod() if mod()!="X0" else "A2"}/mesh/'
os.makedirs(OUT, exist_ok=True)
GIF = ROOT + '/animations/'
AS = ROOT + '/pictures/'
GT = mujoco.mjtGeom
W255 = [255] * 3
PB = [241, 244, 246]
DKB = [0x22, 0x30, 0x3C]
RGBX = [(0.85, 0.23, 0.17, 1), (0.18, 0.62, 0.36, 1), (0.18, 0.44, 0.86, 1)]


def _cone():
    f = OUT + 'cone.stl'
    if not os.path.exists(f):
        TC.cone(radius=1, height=1, sections=40).export(f)
    return f


def mesh(sp, name, m=None, file=None):
    if any(x.name == name for x in sp.meshes):
        return name
    if m is not None:
        file = OUT + name + '.stl'
        m.export(file)
    sp.add_mesh(name=name, file=file, inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
    return name


def g(body, type=None, size=None, pos=(0, 0, 0), rgba=(0.5, 0.5, 0.5, 1), quat=(1, 0, 0, 0), meshname=None, **k):
    kw = dict(pos=pos, rgba=rgba, quat=quat)
    if meshname:
        x = body.add_geom(type=GT.mjGEOM_MESH, meshname=meshname, **kw)
    else:
        x = body.add_geom(type=type, size=size, **kw)
    x.group = 0
    x.contype = 0
    x.conaffinity = 0
    x.mass = 0.001
    for a, b in k.items():
        setattr(x, a, b)
    return x


def axes(sp, body, L=0.12, r=None, pos=(0, 0, 0), quat=(1, 0, 0, 0), alpha=1.0):
    """red x, green y, blue z arrows"""
    r = r or L * 0.045
    c = f'cone{int(L*1e4)}_{int(r*1e5)}'
    if not any(x.name == c for x in sp.meshes):
        q = sp.add_mesh(name=c, file=_cone(), scale=[r * 2.6, r * 2.6, L * 0.24], inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
    f = body.add_frame(pos=pos, quat=quat)
    for i, qt in enumerate(([0.70710678, 0, 0.70710678, 0], [0.70710678, -0.70710678, 0, 0], [1, 0, 0, 0])):
        d = np.eye(3)[i]
        col = list(RGBX[i])
        col[3] = alpha
        a = g(body, GT.mjGEOM_CYLINDER, [r, L * 0.40, 0], tuple(d * L * 0.40), col, qt)
        a.set_frame(f)
        b = g(body, pos=tuple(d * L * 0.80), rgba=col, quat=qt, meshname=c)
        b.set_frame(f)
        # mujoco recentres meshes on their centroid: a cone's centroid sits 1/4 up, so shift
        b.pos = list(d * L * 0.80)
    s = g(body, GT.mjGEOM_SPHERE, [r * 1.7, 0, 0], (0, 0, 0), (0.09, 0.13, 0.17, alpha))
    s.set_frame(f)


def plane(sp, body, s=1.0, col=(0.23, 0.28, 0.33, 1), nose=(0.894, 0.341, 0.18, 1), pre=''):
    """own toy aircraft: nose +x, left wing +y, up +z"""
    g(body, GT.mjGEOM_CAPSULE, [0.035 * s, 0.16 * s, 0], (0, 0, 0), col, (0.7071, 0, 0.7071, 0))
    g(body, GT.mjGEOM_ELLIPSOID, [0.062 * s, 0.036 * s, 0.036 * s], (0.175 * s, 0, 0), nose)
    g(body, GT.mjGEOM_ELLIPSOID, [0.052 * s, 0.24 * s, 0.0085 * s], (0.02 * s, 0, 0.004 * s), (0.62, 0.67, 0.72, 1))
    g(body, GT.mjGEOM_ELLIPSOID, [0.03 * s, 0.085 * s, 0.007 * s], (-0.165 * s, 0, 0.01 * s), (0.62, 0.67, 0.72, 1))
    g(body, GT.mjGEOM_ELLIPSOID, [0.034 * s, 0.007 * s, 0.062 * s], (-0.17 * s, 0, 0.052 * s), nose)
    g(body, GT.mjGEOM_ELLIPSOID, [0.045 * s, 0.02 * s, 0.022 * s], (0.075 * s, 0, 0.028 * s), (0.043, 0.541, 0.561, 1))


class Cam:
    def __init__(s, look, dist, az, el, fovy, w, h):
        a, e = np.radians(az), np.radians(el)
        s.f = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
        s.r = np.array([np.sin(a), -np.cos(a), 0])
        s.u = np.cross(s.r, s.f)
        s.c = np.array(look) - dist * s.f
        s.k = h / 2 / np.tan(np.radians(fovy) / 2)
        s.w, s.h = w, h

    def __call__(s, p):
        d = np.asarray(p, float) - s.c
        z = d @ s.f
        return (s.w / 2 + d @ s.r / z * s.k, s.h / 2 - d @ s.u / z * s.k)


def quat(R):
    q = Rot.from_matrix(R).as_quat()
    return np.array([q[3], q[0], q[1], q[2]])


def setb(r, name, pos=None, R=None):
    i = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, name)
    if pos is not None:
        r.m.body_pos[i] = pos
    if R is not None:
        r.m.body_quat[i] = quat(R)


rx = lambda a: Rot.from_euler('x', a).as_matrix()
ry = lambda a: Rot.from_euler('y', a).as_matrix()
rz = lambda a: Rot.from_euler('z', a).as_matrix()
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))


def cup_mesh():
    b = TC.revolve(np.array([[0, 0], [0.030, 0], [0.040, 0.09], [0.036, 0.09], [0.027, 0.006], [0, 0.006]]), sections=64)
    h = TC.torus(major_radius=0.024, minor_radius=0.005, major_sections=40, minor_sections=16)
    h.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    h.apply_translation([0.052, 0, 0.047])
    return trimesh.util.concatenate([b, h])


def sheet(fn, items, cols=3, wd=620):
    ims = []
    for f, ks in items:
        c = cv2.VideoCapture(f)
        fr = []
        while 1:
            ok, i = c.read()
            if not ok:
                break
            fr.append(i)
        for k in ks:
            i = fr[int(k * (len(fr) - 1))]
            ims.append(cv2.resize(i, (wd, int(i.shape[0] * wd / i.shape[1])), interpolation=3))
    H = max(i.shape[0] for i in ims)
    ims = [np.vstack([i, np.zeros((H - i.shape[0], wd, 3), np.uint8)]) for i in ims]
    while len(ims) % cols:
        ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(fn, np.vstack([np.hstack(ims[k : k + cols]) for k in range(0, len(ims), cols)]))
