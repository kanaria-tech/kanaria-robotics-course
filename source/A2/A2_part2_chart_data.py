import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json
from A2_part2_simulations import *

R = lambda a, n=2: [round(float(v), n) for v in a]
O = {}
idx = lambda T, st=0.02: (np.arange(0, T + 1e-9, st) / 0.002).round().astype(int)
i = idx(2.0)
O['t2'] = [f'{v:.2f}' for v in np.arange(0, 2.0001, 0.02)]
for n, k in dict(kd0=dict(kd=0), kd1=dict(kd=1), kd3=dict(kd=3), kd8=dict(kd=8)).items():
    O[n] = R(lift(**k)[1][i], 1)
i = idx(3.0)
O['t3'] = [f'{v:.2f}' for v in np.arange(0, 3.0001, 0.02)]
for n, k in dict(ki0=dict(kd=3), ki10=dict(kd=3, ki=10), ki40=dict(kd=3, ki=40), ki120=dict(kd=3, ki=120), wind=dict(kd=3, ki=120, windup=True)).items():
    O[n] = R(lift(**k)[1][i], 1)
    print(n, measure(*lift(**k)[:2]))
for n, e in dict(e2=1, e50=25, e80=40).items():
    O[n] = R(lift(kd=3, ff=True, every=e)[1][i], 1)
# noise on derivative
for kd in (3.0,):
    t, q, u = lift(kd=kd, ff=True, noise=math.radians(0.05), T=3)
    print('noise .05deg: torque jitter std', np.std(u[-500:]).round(2), 'max', abs(u[-500:] - TG).max().round(1))
    O['nu'] = R(u[1000:1041], 2)
    t, q2, u2 = lift(kd=kd, ff=True, T=3)
    O['nu0'] = R(u2[1000:1041], 2)
# friction curve
w = np.concatenate([[0], np.linspace(0.02, 2, 40)])
O['fw'] = [f'{v:.2f}' for v in w]
O['fr'] = R(0.6 + 0.4 * np.exp(-((w / 0.12) ** 2)) + 0.25 * w, 3)
O['frc'] = R(0.6 + 0.25 * w, 3)
# trapezoid and min jerk, 1 m
f, T = trap(1, 0.5, 1)
t = np.arange(0, 2.5001, 0.025)
O['tt'] = [f'{v:.3f}' for v in t]
O['trv'] = R([f(x)[1] for x in t], 3)
g = mj(1, 2.5)
O['mjv'] = R([g(x)[1] for x in t], 3)
O['mjp'] = R([g(x)[0] for x in t], 3)
O['mja'] = R([g(x)[2] for x in t], 3)
print('mj 2.5s peak v', max(O['mjv']), 'peak a', round(10 / math.sqrt(3) / 6.25, 3))
# cascade ratio: s^2/wi + s + wo
t = np.arange(0, 10.01, 0.1)
O['ct'] = [f'{v:.2f}'.rstrip('0').rstrip('.') for v in t]
for n, r in dict(c10=10, c3=3, c1=1, c03=0.3).items():
    x = v = 0.0
    o = []
    dt = 0.002
    for k in range(int(10.01 / dt) + 1):
        if k % 50 == 0:
            o.append(x)
        v += dt * r * ((1 - x) - v)
        x += dt * v
    O[n] = R(o[: len(t)], 3)
    print(n, 'overshoot', round(max(o) - 1, 2))
# inertia versus elbow angle
tl = Two()
O['ib'] = [str(b) + '°' for b in range(0, 181, 30)]
O['iv'] = R([tl.M(math.radians(b))[0][0, 0] for b in range(0, 181, 30)])
print('inertia', O['iv'])
# via points: 1-D, times 0,1,2,3
from scipy.interpolate import CubicSpline, PchipInterpolator

P = np.array([0, 0.8, 0.9, 0.2])
cs = CubicSpline([0, 1, 2, 3], P, bc_type='clamped')
t = np.arange(0, 3.001, 0.03)
O['vt'] = [f'{v:.2f}' for v in t]
O['vs'] = R(cs(t), 3)
O['vst'] = R([P[min(int(x), 2)] + (P[min(int(x), 2) + 1] - P[min(int(x), 2)]) * mj(1, 1)(x - min(int(x), 2))[0] for x in t], 3)
print('spline max', max(O['vs']), 'speed at via', cs(1, 1).round(2), cs(2, 1).round(2))
O['vsv'] = R(cs(t, 1), 3)
O['vstv'] = R([(P[min(int(x), 2) + 1] - P[min(int(x), 2)]) * mj(1, 1)(x - min(int(x), 2))[1] for x in t], 3)
print('peak speed spline', np.abs(O['vsv']).max(), 'stops', np.abs(O['vstv']).max())
# ---- added with the second edition
from A2_part2_arm import run

# speed of the trapezoid for three distances
t = np.arange(0, 2.5001, 0.02)
O['sm'] = [f'{v:.2f}' for v in t]
for n, D in dict(sm100=1.0, sm25=0.25, sm10=0.10).items():
    f, T = trap(D, 0.5, 1)
    O[n] = R([f(x)[1] for x in t], 3)
# energy of a pendulum, step 0.03 s, two orders of the two lines (percent of the start)
def energy(semi, h=0.03, T=9.0):
    q, w, o = math.radians(50), 0.0, [100.0]
    E0 = 9.81 * (1 - math.cos(q))
    for _ in range(round(T / h)):
        a = -9.81 * math.sin(q)
        if semi:
            w += h * a
            q += h * w
        else:
            q, w = q + h * w, w + h * a
        o.append(100 * (0.5 * w * w + 9.81 * (1 - math.cos(q))) / E0)
    return o
O['et'] = [f'{v:.2f}' for v in np.arange(0, 9.0001, 0.03)][::3]
O['eex'], O['ese'] = R(energy(False), 1)[::3], R(energy(True), 1)[::3]
# acceleration: trapezoid and S-curve (jerk 4 m/s3), 1 m, 0.5 m/s, 1 m/s2
def scurve(t, D=1.0, v=0.5, a=1.0, j=4.0):
    tj, tr = a / j, v / a + a / j
    T = D / v + tr
    ramp = lambda x: 0.0 if x <= 0 or x >= tr else j * x if x < tj else a if x < tr - tj else j * (tr - x)
    return ramp(t) - ramp(t - (T - tr))
t = np.arange(0, 2.8001, 0.0125)
O['at'] = [f'{v:.4f}' for v in t]
O['atr'] = R([1.0 if 0 < x <= 0.5 else -1.0 if 2.0 < x <= 2.5 else 0.0 for x in t], 3)
O['asc'] = R([scurve(x) for x in t], 3)
v_ = np.cumsum([scurve(x) for x in np.arange(0, 3, 1e-4)]) * 1e-4
print('S-curve: total', 1 / 0.5 + 0.75, 's, top speed', v_.max().round(3), 'way', (v_.sum() * 1e-4).round(3))
# four ways to treat the memory at the motor limit, Kp 20 Ki 120 Kd 3
for n, k in dict(wb=dict(clamp=False, back=0.1), wm=dict(clamp=False, most=5.0)).items():
    o = run(kd=3, ki=120, T=6.0, **k)
    O[n] = R(o.q[idx(3.0)], 1)
    print(n, 'highest', o.q.max().round(1), 'final', o.q[-1].round(2), ' held 1 s:', run(kd=3, ki=120, T=8.0, held_until=1.0, **k).q.max().round(1))
# swing that is left with a slow loop
ev = [1] + list(range(5, 41, 1))
O['lt'] = [f'{2 * e}' for e in ev]
O['ls'] = R([np.ptp(run(kd=3, model=1.2, every=e, T=12.0).q[-500:]) for e in ev], 1)
print('swing left at 50, 56, 58, 60, 62, 70, 80 ms', [O['ls'][O['lt'].index(str(x))] for x in (50, 56, 58, 60, 62, 70, 80)])
json.dump(O, open((ROOT + '/A2/A2_part2_chart_data.json'), 'w'))
