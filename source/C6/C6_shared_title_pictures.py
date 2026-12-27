import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import mujoco

do = do_(sys.argv[1:])


def render(xml, cam, W=2000, H=1125, ss=1.0, spec=None):
    m = mujoco.MjModel.from_xml_string(xml) if spec is None else spec.compile()
    m.vis.global_.offwidth = int(W * ss)
    m.vis.global_.offheight = int(H * ss)
    m.vis.quality.shadowsize = 4096
    m.vis.quality.offsamples = 8
    d = mujoco.MjData(m)
    if m.nkey:
        mujoco.mj_resetDataKeyframe(m, d, 0)
    mujoco.mj_forward(m, d)
    r = mujoco.Renderer(m, int(H * ss), int(W * ss))
    c = mujoco.MjvCamera()
    c.lookat[:], c.distance, c.azimuth, c.elevation = cam
    r.update_scene(d, c)
    r.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = 1
    r.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = 1
    a = r.render().copy()
    r.close()
    return a


def grade(a, fn, x0=760, x1=1250, dark=0.80):
    H, W = a.shape[:2]
    xx = np.arange(W)[None, :, None]
    f = np.clip((xx - x0) / (x1 - x0), 0, 1)
    f = f * f * (3 - 2 * f)
    bg = np.array([15, 23, 31.0])
    o = a * (f * (1) + (1 - f) * (1 - dark)) + bg * (1 - f) * dark
    o = np.clip(o, 0, 255).astype(np.uint8)
    cv2.imwrite(AS + fn, o[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/C6/h.jpg', cv2.resize(o[..., ::-1], (1000, 562), interpolation=cv2.INTER_AREA))


# FIGURE C6_part1_title_picture.jpg
#        C6, part 1, slide 1 "Who decides what happens next?" | Title picture
#        only this one: python3 C6/C6_shared_title_pictures.py h1
if do('h1'):
    doors = ''
    L = 16.0
    for i in range(6):
        for sd in (-1, 1):
            x = 1.2 + i * 2.5
            if sd == -1 and i == 2:
                continue
            doors += f'<geom type="box" pos="{x} {sd*1.19} 1.05" size=".46 .02 1.05" material="door"/><geom type="box" pos="{x} {sd*1.185} 1.05" size=".52 .012 1.12" material="frame"/><geom type="sphere" pos="{x+.36} {sd*1.15} 1.0" size=".03" material="brass"/><geom type="sphere" pos="{x+1.25} {sd*1.16} 1.75" size=".07" material="lamp"/>'
    X = 6.2
    xml = f'''<mujoco><visual><headlight ambient=".10 .11 .14" diffuse=".05 .05 .07" specular="0 0 0"/><map znear=".01"/></visual>
<asset><texture name="sky" type="skybox" builtin="flat" rgb1=".04 .06 .08" width="64" height="64"/><texture name="car" type="2d" builtin="checker" rgb1=".26 .32 .38" rgb2=".22 .28 .34" width="256" height="256"/><material name="floor" texture="car" texrepeat="10 3" reflectance=".10"/><material name="wall" rgba=".34 .40 .46 1"/><material name="door" rgba=".28 .20 .14 1"/><material name="frame" rgba=".20 .25 .30 1"/><material name="brass" rgba=".9 .66 .25 1" specular="1"/><material name="lamp" rgba="1 .82 .5 1" emission=".9"/><material name="warm" rgba="1 .86 .62 1" emission=".75"/><material name="white" rgba=".90 .93 .95 1" specular=".5"/><material name="dark" rgba=".09 .13 .17 1" specular=".6"/><material name="teal" rgba=".10 .85 .85 1" emission=".9"/><material name="orange" rgba=".894 .341 .18 1"/></asset>
<worldbody><light pos="{X} -2.4 1.9" dir="-.05 1 -.62" diffuse="3.6 2.6 1.4" specular=".4 .3 .2" cutoff="62" exponent="2" attenuation="1 .05 .05" castshadow="true"/><light pos="1.5 0 2.3" dir="1 0 -.45" diffuse=".28 .32 .42" cutoff="80" castshadow="false"/>
{''.join(f'<light pos="{2.45+i*2.5} 0 2.35" dir="0 0 -1" diffuse=".20 .15 .08" cutoff="85" castshadow="false"/>' for i in range(5))}
<geom type="plane" size="20 6 .1" pos="8 0 0" material="floor"/><geom type="box" pos="8 1.3 1.3" size="9 .1 1.3" material="wall"/><geom type="box" pos="{(X-.55-1)/2} -1.3 1.3" size="{(X-.55+1)/2} .1 1.3" material="wall"/><geom type="box" pos="{X+.55+5} -1.3 1.3" size="5 .1 1.3" material="wall"/><geom type="box" pos="{X} -1.3 2.4" size=".56 .1 .3" material="wall"/><geom type="box" pos="16.6 0 1.3" size=".1 1.3 1.3" material="wall"/><geom type="box" pos="{X} -4.2 1.4" size="2.4 .05 1.4" material="warm"/>
<body pos="{X+.52} -1.42 1.05" euler="0 0 -78"><geom type="box" pos=".46 0 0" size=".46 .02 1.05" material="door"/></body>{doors}
<body pos="{X-.9} .12 0" euler="0 0 190"><geom type="cylinder" pos="0 0 .16" size=".25 .10" material="dark"/><geom type="cylinder" pos="0 0 .56" size=".23 .31" material="white"/><geom type="cylinder" pos="0 0 .88" size=".235 .02" material="orange"/><geom type="ellipsoid" pos="0 0 .90" size=".22 .22 .10" material="white"/><geom type="box" pos=".10 0 1.06" euler="0 -18 0" size=".02 .15 .10" material="dark"/><geom type="box" pos=".117 .055 1.075" euler="0 -18 0" size=".006 .022 .03" material="teal"/><geom type="box" pos=".117 -.055 1.075" euler="0 -18 0" size=".006 .022 .03" material="teal"/><geom type="cylinder" pos="0 0 .30" size=".252 .012" material="teal"/></body></worldbody></mujoco>'''
    a = render(xml.replace('.10 .11 .14', '.13 .15 .19'), ([4.35, 0.62, 0.74], 3.9, 3, -8))
    grade(a, 'C6_part1_title_picture.jpg', 700, 1150, 0.72)

# FIGURE C6_part2_title_picture.jpg
#        C6, part 2, slide 1 "Thinking ahead" | Title picture
#        only this one: python3 C6/C6_shared_title_pictures.py h2
if do('h2'):
    # a kitchen in the evening: Stretch 3 in front of a counter with kettle and cup
    MEN = ROOT + '/models/mujoco_menagerie/'
    import glob

    sp = mujoco.MjSpec.from_file(MEN + 'hello_robot_stretch_3/stretch.xml')
    for l in list(sp.lights):
        l.delete() if hasattr(l, 'delete') else sp.delete(l)
    w = sp.worldbody
    B = mujoco.mjtGeom.mjGEOM_BOX
    Cc = mujoco.mjtGeom.mjGEOM_CYLINDER
    Sg = mujoco.mjtGeom.mjGEOM_SPHERE
    Eg = mujoco.mjtGeom.mjGEOM_ELLIPSOID
    Cp = mujoco.mjtGeom.mjGEOM_CAPSULE

    def mt(n, rgba, e=0, sp_=0.3, rf=0.0):
        m = sp.add_material()
        m.name = n
        m.rgba = rgba
        m.emission = e
        m.specular = sp_
        m.reflectance = rf
        return n

    mt('fl', [0.20, 0.26, 0.32, 1], rf=0.12)
    mt('wl', [0.32, 0.38, 0.44, 1])
    mt('wd', [0.52, 0.33, 0.18, 1])
    mt('cb', [0.24, 0.31, 0.38, 1])
    mt('top', [0.70, 0.66, 0.60, 1], sp_=0.6)
    mt('tl', [0.05, 0.56, 0.58, 1], sp_=0.9)
    mt('wh', [0.95, 0.95, 0.92, 1], sp_=0.8)
    mt('lp', [1, 0.80, 0.48, 1], e=1.0)
    mt('dk', [0.08, 0.12, 0.16, 1], sp_=0.6)
    mt('hot', [0.95, 0.30, 0.12, 1], e=0.9)
    mt('tea', [0.45, 0.20, 0.05, 1])
    mt('st', [1, 1, 1, 0.05])
    mt('win', [0.16, 0.22, 0.36, 1], e=0.35)

    def G_(t, pos, size, mat, q=None):
        g = w.add_geom()
        g.type = t
        g.pos = pos
        g.size = (list(size) + [0, 0, 0])[:3]
        g.material = mat
        g.contype = 0
        g.conaffinity = 0
        if q:
            g.quat = q

    G_(mujoco.mjtGeom.mjGEOM_PLANE, [0.001, 0, 0], [8, 8, 0.1], 'fl')
    G_(B, [0, 1.55, 1.4], [4, 0.05, 1.4], 'wl')
    G_(B, [0.35, 1.2, 0.43], [1.7, 0.30, 0.43], 'cb')
    G_(B, [0.35, 1.19, 0.88], [1.74, 0.33, 0.02], 'top')
    for i in range(5):
        G_(B, [-1.0 + i * 0.68, 0.895, 0.45], [0.32, 0.012, 0.36], 'cb')
        G_(B, [-1.0 + i * 0.68, 0.875, 0.75], [0.10, 0.012, 0.01], 'top')
    G_(B, [0.95, 1.32, 1.62], [0.85, 0.16, 0.26], 'wd')
    G_(B, [0.95, 1.158, 1.62], [0.006, 0.006, 0.26], 'dk')
    G_(B, [-0.75, 1.49, 1.65], [0.45, 0.01, 0.35], 'win')
    [
        G_(B, [-0.75 + a, 1.47, 1.65 + b], s_, 'top')
        for a, b, s_ in (
            (0, 0.36, [0.48, 0.015, 0.02]),
            (0, -0.36, [0.48, 0.015, 0.02]),
            (0.46, 0, [0.02, 0.015, 0.38]),
            (-0.46, 0, [0.02, 0.015, 0.38]),
            (0, 0, [0.012, 0.015, 0.36]),
        )
    ]
    G_(Cc, [1.05, 1.12, 0.905], [0.12, 0.006], 'hot')
    G_(Cc, [1.05, 1.12, 0.99], [0.10, 0.08], 'tl')
    G_(Eg, [1.05, 1.12, 1.07], [0.10, 0.10, 0.04], 'tl')
    G_(Sg, [1.05, 1.12, 1.12], [0.018], 'dk')
    q = [c_(0.9 / 2), 0, s_(0.9 / 2), 0]
    G_(Cp, [1.17, 1.12, 1.04], [0.018, 0.05], 'tl', q)
    for i in range(9):
        a = pi * i / 8
        G_(Sg, [1.05 + 0.085 * c_(a), 1.12, 1.10 + 0.10 * s_(a)], [0.013], 'dk')
    r_ = np.random.default_rng(2)
    for i in range(16):
        G_(Sg, [1.23 + 0.02 * i * 0.5 + r_.normal() * 0.012, 1.12, 1.09 + i * 0.032], [0.022 + i * 0.0048], 'st')
    G_(Cc, [0.45, 1.05, 0.945], [0.040, 0.045], 'wh')
    G_(Cc, [0.45, 1.05, 0.988], [0.034, 0.003], 'tea')
    G_(Cc, [0.45, 1.05, 0.903], [0.075, 0.004], 'wh')
    G_(B, [0.12, 1.12, 0.97], [0.05, 0.035, 0.07], 'orange' if False else 'hot')
    for x in (0.45, 1.05):
        G_(Cc, [x, 1.05, 2.35], [0.006, 0.35], 'dk')
        G_(Sg, [x, 1.05, 1.98], [0.05], 'lp')
    for x, di in ((0.45, [1.5, 1.15, 0.65]), (1.05, [1.3, 1.0, 0.6])):
        l = w.add_light()
        l.pos = [x, 0.95, 1.93]
        l.dir = [0, -0.12, -1]
        l.diffuse = di
        l.specular = [0.3, 0.3, 0.2]
        l.cutoff = 80
        l.exponent = 1
        l.castshadow = True
        l.attenuation = [1, 0.1, 0.1]
    l = w.add_light()
    l.pos = [-1.5, -3, 2.6]
    l.dir = [0.4, 0.8, -0.5]
    l.diffuse = [0.30, 0.36, 0.46]
    l.cutoff = 80
    l.castshadow = False
    sp.visual.headlight.ambient = [0.15, 0.17, 0.21]
    sp.visual.headlight.diffuse = [0.10, 0.11, 0.13]
    sp.visual.headlight.specular = [0, 0, 0]
    sp.visual.map.znear = 0.01
    try:
        sp.key('home')
    except Exception as e:
        print(e)
    m = sp.compile()
    d = mujoco.MjData(m)
    print([m.joint(i).name for i in range(m.njnt)], m.nkey)
    if m.nkey:
        mujoco.mj_resetDataKeyframe(m, d, 0)
    J = lambda n: m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n)]
    try:
        fj = [i for i in range(m.njnt) if m.jnt_type[i] == 0][0]
        a = m.jnt_qposadr[fj]
        yaw = pi
        d.qpos[a : a + 3] = [0.62, 0.12, 0]
        d.qpos[a + 3 : a + 7] = [c_(yaw / 2), 0, 0, s_(yaw / 2)]
    except IndexError:
        print('no free joint')
    for n, v in (
        ('joint_lift', 0.86),
        ('joint_wrist_yaw', 0.0),
        ('joint_wrist_pitch', -0.15),
        ('joint_head_pan', -1.35),
        ('joint_head_tilt', -0.35),
        *[(f'joint_arm_l{i}', 0.055) for i in range(4)],
    ):
        try:
            d.qpos[J(n)] = v
        except Exception as e:
            print(n, e)
    W, H = 2000, 1125
    m.vis.global_.offwidth = W
    m.vis.global_.offheight = H
    m.vis.quality.shadowsize = 4096
    mujoco.mj_forward(m, d)
    r = mujoco.Renderer(m, H, W)
    c = mujoco.MjvCamera()
    c.lookat[:] = [0.10, 0.9, 0.92]
    c.distance = 3.0
    c.azimuth = 72
    c.elevation = -10
    r.update_scene(d, c)
    r.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = 1
    a = r.render().copy()
    r.close()
    grade(a, 'C6_part2_title_picture.jpg', 780, 1180, 0.74)
