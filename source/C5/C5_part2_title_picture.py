import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C5_part2_car_models_and_hybrid_a_star import *
import cv2, mujoco

W, H = 2000, 1125
world, cars, G_ = lot()
S_ = (3.2, 7.6, 0.0)
P, E, _ = solve(world, S_, G_, 6)
print(len(E))
B = []


def carb(q, col, em=0):
    x, y, t = q[:3]
    e = f'0 0 {math.degrees(t):.2f}'
    m = ' material="paint"'
    B.append(
        f'<body pos="{x:.3f} {y:.3f} 0" euler="{e}"><geom type="box" pos="{LEN/2-REAR:.2f} 0 .52" size="{LEN/2-.12:.2f} {WID/2-.06:.2f} .22" rgba="{col}"{m}/><geom type="capsule" fromto="{-REAR+.25:.2f} {-WID/2+.22:.2f} .52 {-REAR+.25:.2f} {WID/2-.22:.2f} .52" size=".24" rgba="{col}"{m}/><geom type="capsule" fromto="{LEN-REAR-.25:.2f} {-WID/2+.22:.2f} .50 {LEN-REAR-.25:.2f} {WID/2-.22:.2f} .50" size=".22" rgba="{col}"{m}/><geom type="box" pos="{L_/2-.30:.2f} 0 .93" size="1.02 .72 .20" rgba=".05 .08 .11 1"{m}/><geom type="box" pos="{L_/2-.36:.2f} 0 1.16" size=".80 .66 .035" rgba="{col}"{m}/>'
        + ''.join(
            f'<geom type="cylinder" pos="{a} {b} .33" euler="90 0 0" size=".33 .12" rgba=".05 .06 .07 1"/>'
            for a in (0, L_)
            for b in (-WID / 2 + 0.1, WID / 2 - 0.1)
        )
        + f'<geom type="sphere" pos="{LEN-REAR-.08:.2f} .62 .56" size=".12" rgba="1 .95 .75 1" material="glow"/><geom type="sphere" pos="{LEN-REAR-.08:.2f} -.62 .56" size=".12" rgba="1 .95 .75 1" material="glow"/></body>'
    )


for q in cars:
    carb(q, '.30 .38 .46 1')
carb(P[int(len(P) * 0.55)], '.05 .66 .68 1')
r = np.random.default_rng(0)
EE = [e for e in E if e[3] != 0]
EE = [EE[i] for i in sorted(r.permutation(len(EE))[:2600])]
for e in EE:
    x, y, t, d, st = e[:5]
    kp = math.tan(st * SMAX) / L_
    l = -d * 0.7
    t2 = t + kp * l
    x2, y2 = x + l * c_((t + t2) / 2), y + l * s_((t + t2) / 2)
    c = '.50 .44 .98 .9' if d > 0 else '.95 .42 .22 .9'
    B.append(f'<geom type="capsule" fromto="{x:.3f} {y:.3f} .04 {x2:.3f} {y2:.3f} .04" size=".022" rgba="{c}" material="glow"/>')
for a, b in zip(P[::3], P[3::3]):
    B.append(f'<geom type="capsule" fromto="{a[0]:.3f} {a[1]:.3f} .07 {b[0]:.3f} {b[1]:.3f} .07" size=".075" rgba="1 .78 .32 1" material="glow"/>')
for i in range(10):
    x = 1.75 + (i - 0.5) * 2.75
    for y in (2.6, 12.4):
        B.append(f'<geom type="box" pos="{x:.2f} {y} .005" size=".05 2.6 .006" rgba=".62 .70 .76 1"/>')
bx = box(*G_, 0.05) + [box(*G_, 0.05)[0]]
for a, b in zip(bx, bx[1:]):
    B.append(f'<geom type="capsule" fromto="{a[0]:.3f} {a[1]:.3f} .05 {b[0]:.3f} {b[1]:.3f} .05" size=".05" rgba=".3 .92 .58 1" material="glow"/>')
xml = f'''<mujoco><compiler angle="degree"/><visual><global offwidth="{W}" offheight="{H}" fovy="30"/><headlight ambient=".32 .32 .34" diffuse=".15 .15 .17" specular=".1 .1 .1"/><quality shadowsize="4096" offsamples="8"/></visual><asset><material name="glow" emission=".8" specular="0"/><material name="paint" specular=".6" shininess=".7" reflectance="0"/></asset><worldbody><light pos="20 -6 16" dir="-.35 .55 -1" diffuse=".6 .6 .64" castshadow="true"/><geom type="plane" size="80 80 .1" rgba=".21 .29 .36 1"/>{"".join(B)}</worldbody></mujoco>'''
m = mujoco.MjModel.from_xml_string(xml)
d = mujoco.MjData(m)
mujoco.mj_forward(m, d)
R = mujoco.Renderer(m, H, W, max_geom=20000)
cam = mujoco.MjvCamera()
cam.lookat[:] = (8.6, 8.6, 0)
cam.distance = 25.5
cam.azimuth = 66
cam.elevation = -37
R.update_scene(d, cam)
im = R.render().astype(np.float32)
bg = np.array([34, 48, 60], np.float32)
xx, yy = np.meshgrid(np.arange(W), np.arange(H))
ramp = np.clip((xx - 760) / 420, 0, 1)[..., None]
ramp = ramp * ramp * (3 - 2 * ramp)
out = np.clip(bg * (1 - ramp) + im * ramp, 0, 255).astype(np.uint8)

# FIGURE C5_part2_title_picture.jpg
#        C5, part 2, slide 1 "Ways for real machines" | Title picture
cv2.imwrite(AS + 'C5_part2_title_picture.jpg', out[..., ::-1], [1, 93])
