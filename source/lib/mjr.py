"""MuJoCo cut-out renderer: transparent PNG frames of real robot models."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import os

os.environ.setdefault('MUJOCO_GL', 'egl') if sys.platform == 'linux' else None  # rendering without a screen
import mujoco, numpy as np, cv2

MEN = ROOT + '/models/mujoco_menagerie/'


class Robot:
    def __init__(s, path=None, w=900, h=900, ss=2, spec=None, amb=0.42, key=None, fovy=28):
        sp = spec or mujoco.MjSpec.from_file(path if path.startswith('/') else MEN + path)
        sp.visual.global_.offwidth = w * ss
        sp.visual.global_.offheight = h * ss
        sp.visual.global_.fovy = fovy
        sp.visual.headlight.ambient = [amb] * 3
        sp.visual.headlight.diffuse = [0.35] * 3
        sp.visual.headlight.specular = [0.15] * 3
        sp.visual.quality.shadowsize = 4096
        sp.visual.quality.offsamples = 0  # frames are supersampled anyway: half the cost
        for p, dv, df in (([2, -3, 5], [-0.35, 0.5, -0.8], 0.55), ([-3, -2, 3], [0.6, 0.4, -0.6], 0.28)):
            l = sp.worldbody.add_light()
            l.pos = p
            l.dir = dv
            l.diffuse = [df] * 3
            l.type = mujoco.mjtLightType.mjLIGHT_DIRECTIONAL
            l.castshadow = False
        s.m = sp.compile()
        s.d = mujoco.MjData(s.m)
        s.w, s.h, s.ss = w, h, ss
        if s.m.nkey and key is not None:
            mujoco.mj_resetDataKeyframe(s.m, s.d, key)
        mujoco.mj_forward(s.m, s.d)
        s.r = mujoco.Renderer(s.m, h * ss, w * ss)
        s.opt = mujoco.MjvOption()
        s.opt.geomgroup[:] = 0
        s.opt.geomgroup[:3] = 1
        s.opt.sitegroup[:] = 0
        s.cam = mujoco.MjvCamera()

    def view(s, look, dist, az, el):
        s.cam.lookat[:] = look
        s.cam.distance = dist
        s.cam.azimuth = az
        s.cam.elevation = el
        return s

    def jq(s, name):
        return s.m.jnt_qposadr[mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_JOINT, name)]

    def frame(s, fwd=True):
        if fwd:
            mujoco.mj_forward(s.m, s.d)
        s.r.update_scene(s.d, s.cam, s.opt)
        rgb = s.r.render().copy()
        s.r.enable_segmentation_rendering()
        s.r.update_scene(s.d, s.cam, s.opt)
        seg = s.r.render()[..., 0]
        s.r.disable_segmentation_rendering()
        a = (seg >= 0).astype(np.float32)
        f = rgb.astype(np.float32) * a[..., None]
        f = cv2.resize(f, (s.w, s.h), interpolation=cv2.INTER_AREA)
        a = cv2.resize(a, (s.w, s.h), interpolation=cv2.INTER_AREA)
        col = np.where(a[..., None] > 1e-3, f / np.maximum(a[..., None], 1e-3), 0)
        return np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)


def save(im, fn):
    cv2.imwrite(fn, cv2.cvtColor(im, cv2.COLOR_RGBA2BGRA))


def over(rgba, bg):
    a = rgba[..., 3:4].astype(np.float32) / 255
    return (rgba[..., :3] * a + np.asarray(bg, np.float32) * (1 - a)).astype(np.uint8)
