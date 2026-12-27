"""Every number of lecture C1, part 1, computed again. python C1/C1_part1_numbers.py
Measured values come from C1_part1_measurements.json (made by C1_ros2_programs/part1_measure.py with a real ROS 2 Lyrical)."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, 'C1_part1_measurements.json')))
deg, rad = math.degrees, math.radians


def say(topic, text):
    print(f'{topic:6} {text}')


# C1.1
for k, v in M['order'].items():  # the longest gap in each second: who was created first decides, or chance
    say('C1.G4', f"{k}: gaps between {min(v)} and {max(v)} ms")
g = M['gaps']
for k, v in g.items():
    say('C1.1', f"{k}: longest gap {v['longest_gap_ms']:.0f} ms, blind way at 1 m/s {v['longest_gap_ms'] / 10:.1f} cm, checks in 20 s: {v['checks']}")
say('C1.1', f'watchdog 0.3 s: laser dies at 6.0 s, stop at 6.3 s, way {1.0 * 0.3:.2f} m; without: crash at 9.6 s, way {9.6 - 6.0:.1f} m')
say('C1.1', f'watchdog 0.3 s = {0.3 / 0.1:.0f} periods of 0.1 s')
say('C1.1', f'battery node: 12.6 V, minus 0.01 V per second: 12.5 V after {(12.6 - 12.5) / 0.01:.0f} s')
s = M['sizes']
head = 4 + 8 + 4 + len('laser_link') + 1  # encapsulation, stamp, length of the text, text with its end mark
pad = -(head - 4) % 4
say('C1.G2', f"LaserScan: head {head} + filling {pad} + 7 numbers {7 * 4} + ranges {4 + 360 * 4} + empty intensities 4 = {head + pad + 28 + 4 + 1440 + 4}, measured {s['LaserScan']}")
say('C1.G2', f"picture 1280 x 720 x 3 = {1280 * 720 * 3}, measured message {s['Image']}; Twist {s['Twist']} = 4 + 6 x 8; TransformStamped {s['TransformStamped']}")

# C1.2: one box, three answers (the held picture of the animation)
x, y, th, box, mount = 0.70, 0.55, rad(20), (2.60, 1.70), 0.10
bx, by = box[0] - x, box[1] - y
b = (math.cos(th) * bx + math.sin(th) * by, -math.sin(th) * bx + math.cos(th) * by)
say('C1.2', f'box in base_link ({b[0]:.2f}, {b[1]:.2f}), in laser_link ({b[0] - mount:.2f}, {b[1]:.2f}), in map {box}; robot at ({x}, {y}), {deg(th):.0f} degrees')
say('C1.2', f'90 deg/s x 0.1 s = {90 * 0.1:.0f} deg = {rad(9):.3f} rad, x 3 m = {rad(9) * 3:.2f} m')
say('C1.2', f'exercise: 1.5 rad/s x 0.16 s = {1.5 * 0.16:.3f} rad = {deg(1.5 * 0.16):.1f} deg; straight on 1 m/s x 0.16 s = {0.16 * 100:.0f} cm')
say('C1.2', f'mounting wrong by 2 deg: at 5 m {rad(2) * 5 * 100:.1f} cm')
say('C1.2', f'spin test: laser stamp 0.1 s wrong, 45 deg/s: 4.5 deg, {rad(4.5) * 3 * 100:.1f} cm at 3 m; wheels 4 % too much: {0.04 * 360:.1f} deg after one round')
v, w = 1.0, 1.5
for hz, m in M['tf'].items():
    exact = 1000 * v / w * (1 - math.cos(w / int(hz) / 2))  # the height of the arc; the rule is its upper bound
    say('C1.G6', f"{hz} per second: exact {exact:.3f} mm, at most v |w| T^2 / 8 = {1000 * v * w / int(hz) ** 2 / 8:.3f} mm, tf2 measured {m['worst_mm']} mm")
say('C1.G6', f'20 per second: {1000 * v * w / 20 ** 2 / 8:.2f} mm')
t = M['tfwait']
for k, v_ in t.items():
    say('C1.G6', f"frames 40 ms late, {k}: {v_['answered']} of {v_['asked']} answered, mean wait {v_['mean_wait_ms']} ms")

# C1.3
MB, GB = 1e6, 1e9
for name, bps in (('laser', s['LaserScan'] * 10), ('3D laser', 200000 * 16), ('camera, 100 kB', 1e5 * 30), ('depth raw', 1280 * 720 * 2 * 30), ('camera raw', 1280 * 720 * 3 * 30)):
    say('C1.3', f'{name}: {bps / MB:.3f} MB/s, {bps * 3600 / GB:.3f} GB per hour')
say('C1.3', f'256 GB card, raw camera: {256 / (1280 * 720 * 3 * 30 * 3600 / GB) * 60:.0f} minutes')
for d, q in M['queue'].items():
    say('C1.3', f"depth {d}: steady age {q['steady_mean_ms']} ms (at most {q['steady_max_ms']} ms), at 1 m/s {q['steady_mean_ms'] / 10:.0f} cm; rule N x 0.1 s = {int(d) * 0.1:.1f} s")
say('C1.3', f'first fill of the queue: {1 / 0.1 - 1 / 0.15:.1f} messages per second stay, depth 10 is full after about {10 / (1 / 0.1 - 1 / 0.15):.1f} s; the age grows by 1 - 0.1 / 0.15 = {1 - 0.1 / 0.15:.2f} s per second')
say('C1.3', 'recording: 21.6 s, 2,253 messages, stops for 1.5 m after 15.3 s and for 1.0 m after 17.0 s: speed ' + f'{0.5 / 1.7:.2f} m/s')
for p, kb in (('none', 1356), ('zstd_fast', 192), ('zstd_small', 152)):
    say('C1.G7', f'the same bag, preset {p}: {kb} kB, {1356 / kb:.1f} times smaller')
say('C1.3', f'exercise: 754 messages, 10.8 s, 328 kB: {328 / 10.8:.0f} kB/s')

say('C1.G7', f"snapshot memory 100 MB: raw camera {100 * 2 ** 20 / (1280 * 720 * 3 * 30):.1f} s, our robot (1.2 MB in 21.6 s) {100 / 1.2 * 21.6 / 60:.0f} min")

# the exercise: the recording of experiment 1, which is delivered with it
E = os.path.join(os.path.dirname(HERE), 'webots_exercises', 'C1_1_mail_robot')
sys.dont_write_bytecode = True  # leave no files in the folder of the exercise
sys.path.insert(0, os.path.join(E, 'controllers', 'mail'))
from corridor import BOX, WALLS, distance  # noqa: E402

L = [json.loads(line) for line in open(os.path.join(E, 'recordings', 'as_delivered.jsonl'))]
scans, cmds, odo = ([a for a in L if a['topic'] == k] for k in ('/scan', '/cmd_vel', '/odom'))
stop = next(i for i, c in enumerate(cmds) if c['msg']['v'] == 0 and c['msg']['w'] == 0)
say('exerc.', f"a scan is {cmds[0]['t'] - scans[0]['msg']['stamp']:.2f} s old when the navigator reads it and answers")
for i in (stop - 1, stop):
    say('exerc.', f"scan of {scans[i]['msg']['stamp']:.2f} s: smallest distance ahead {min(scans[i]['msg']['ranges'][170:190]):.3f} m, command {cmds[i]['msg']['v']} m/s")
rest = distance(odo[-1]['msg']['x'], odo[-1]['msg']['y'], BOX)
say('exerc.', f"the robot stands {100 * rest:.0f} cm before the box, so it drove {100 * (min(scans[stop]['msg']['ranges'][170:190]) - rest):.0f} cm after this scan")
pose = {round(o['msg']['stamp'], 2): (o['msg']['x'], o['msg']['y'], o['msg']['theta']) for o in odo}
for delay in (0, 0.16):
    err = {True: [], False: []}
    for sc in scans:
        t0 = round(sc['msg']['stamp'], 2)
        turn = abs(pose[round(t0 + 0.16, 2)][2] - pose[t0][2]) > 1e-3
        px, py, th = pose[round(t0 + delay, 2)]
        err[turn] += [distance(px + r * math.cos(th + rad(179.5 - i)), py + r * math.sin(th + rad(179.5 - i)), WALLS + BOX) for i, r in enumerate(sc['msg']['ranges']) if i % 4 == 0 and r < 6]
    a = err[True] + err[False]
    say('exerc.', f'map with a pose {delay} s too new: mean error {100 * sum(a) / len(a):.1f} cm, over 10 cm: {100 * sum(e > 0.1 for e in a) / len(a):.0f} %; '
        f'in the {len(err[True]) // 90} scans of the turn {100 * sum(err[True]) / len(err[True]):.0f} cm, in the {len(err[False]) // 90} others {100 * sum(err[False]) / len(err[False]):.1f} cm')
say('exerc.', f'how fast? (0.6 - 0.17) m / (0.16 + 0.1) s = {(0.6 - 0.17) / 0.26:.2f} m/s')

# check yourself
say('check', f'0.5 m/s x 0.4 s = {0.5 * 0.4:.2f} m')
say('check', f'60 deg/s x 0.2 s = {60 * 0.2:.0f} deg = {rad(12):.3f} rad x 4 m = {rad(12) * 4:.2f} m')
say('check', f'640 x 480 x 3 = {640 * 480 * 3} bytes, x 15 = {640 * 480 * 3 * 15 / MB:.1f} MB/s, x 60 = {640 * 480 * 3 * 15 * 60 / MB:.0f} MB')
