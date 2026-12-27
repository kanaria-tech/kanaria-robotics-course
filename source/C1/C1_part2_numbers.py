"""Every number of lecture C1, part 2, computed again. python C1/C1_part2_numbers.py
Measured values come from C1_part2_measurements.json (part2_measure*.py with a real ROS 2 Lyrical), C1_part2_measurements_wifi.json (ping)
and C1_part2_bad_radio_many_runs.json. Results that the pictures need go to C1_part2_numbers.json."""
import json
import math
import os
import random
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/C1_ros2_programs')
from part2_serial_frame import crc16, pack  # noqa: E402

load = lambda n: json.load(open(os.path.join(HERE, n)))
M, WIFI, RUNS = load('C1_part2_measurements.json'), load('C1_part2_measurements_wifi.json'), load('C1_part2_bad_radio_many_runs.json')
OUT = {}


def say(topic, text):
    print(f'{topic:7} {text}')


# Opening
q = sorted(a for _, a in WIFI['round_trip_ms'])
s = sorted(a for _, a in WIFI['same_computer']['round_trip_ms'])
say('Opening', f"Wi-Fi: {WIFI['sent']} sent, {len(q)} back, median {q[len(q) // 2]:.0f} ms, 99% below {q[int(.99 * (len(q) - 1))]:.0f}, worst {q[-1]:.0f}, over 100 ms: {sum(a > 100 for a in q)}")
say('Opening', f'own computer: median {s[len(s) // 2]:.2f} ms, worst {s[-1]:.1f} ms; median ratio {q[len(q) // 2] / s[len(s) // 2]:.0f}')
say('Opening', f'0.4 s at 0.3 m/s = {0.4 * 0.3 * 100:.0f} cm, at 1 m/s {0.4 * 100:.0f} cm')

# C1.4
v, w, b, r = 0.2, 0.5, 0.30, 0.05
left, right = (v - w * b / 2) / r, (v + w * b / 2) / r
say('C1.4', f'wheels: ({v} - {w} x {b / 2}) / {r} = {left:.2f}, ({v} + {w} x {b / 2}) / {r} = {right:.2f} rad/s; measured {M["control"]["wheel speeds"]}')
R = M['control']['ms from the last command to standing wheels']
say('C1.4', f'stop after silence: {min(R)} to {max(R)} ms, {len(R)} times; at 0.2 m/s {0.2 * max(R) / 10:.1f} cm, 0.3 m/s {0.3 * max(R) / 10:.1f} cm, 1 m/s {max(R) / 10:.1f} cm')
say('C1.4', f"twist_mux: {json.dumps(M['mux'])}")
if 'loop' in M:
    for k, L in M['loop'].items():
        say('C1.4', f"loop {k}: median {L['median_us'] / 1000:.3f} ms, 99% {L['p99_us'] / 1000:.2f}, 99.9% {L['p999_us'] / 1000:.2f}, worst {L['worst_us'] / 1000:.2f} of {L['rounds']}; later than one round {L['rounds_later_than_one_period']}; {L['worst_of_the_first_n_rounds_us']}")
say('C1.4', 'a round that takes 1.6 + 9.2 + 1.2 = 12 ms and starts at 40 ms ends at 52 ms; the appointment at 50 ms is left out, the next one is 60 ms')

# C1.5
pairs = lambda n: n * (n - 1) // 2
say('C1.5', f'pairs: {[(n, pairs(n)) for n in (2, 4, 8, 12, 16, 50)]}')
if 'discovery' in M:
    for k, d in M['discovery'].items():
        say('C1.5', f'discovery {k}: {d}')
raw = 640 * 480 * 3
say('C1.5', f'picture 640 x 480 x 3 = {raw:,} bytes; / 1472 = {raw / 1472:.1f} -> {math.ceil(raw / 1472)} pieces; 1500 - 20 - 8 = {1500 - 28}')
for n in (2, 45, 627, 686):
    say('C1.5', f'n = {n}: ' + ', '.join(f'{p:g}% -> {100 * (1 - p / 100) ** n:.1f}%' for p in (0.01, 0.1, 1, 5, 10, 20)))
say('C1.5', f'60,000 / 1344 = {60000 / 1344:.1f} -> {math.ceil(60000 / 1344)}; {raw} / 1344 = {raw / 1344:.1f} -> {math.ceil(raw / 1344)}; scan 1504 / 1344 -> {math.ceil(1504 / 1344)}')
say('C1.5', f'30 raw pictures per second: {30 * raw / 1e6:.1f} MB/s = {30 * raw * 8 / 1e6:.0f} Mbit/s; 10 small pictures of 60 kB: {10 * 60000 * 8 / 1e6:.1f} Mbit/s; 10 scans {10 * 1504 * 8 / 1e3:.0f} kbit/s')
for k, x in M.get('loss', {}).items():
    name, _, p = k.split(', ')
    n, p = {'scan': 2, 'jpeg': 45, 'raw': 686}[name], float(p[:-1]) / 100
    say('C1.5', f"{k}: arrived {x['arrived']} of {x['sent']} (calculated for best effort {300 * (1 - p) ** n:.0f}), median {x.get('median_ms')}, 95% {x.get('p95_ms')}, worst {x.get('worst_ms')} ms")
for r_, d in M['age'].items():
    say('C1.5', f"{r_}: " + '; '.join(f"{k} B: {x['arrived']}/{x['sent']}, median {x.get('median_ms')}, worst {x.get('worst_ms')}" for k, x in d.items()))
say('C1.5', f"clocks: {M['clocks']}")
say('C1.5', f"domain: {M['domain']}; mismatch: { {k: x['arrived'] for k, x in M['mismatch'].items()} }")

# C1.6: the cable falls out (the animation prints the same numbers)
for wd in (None, 0.3):
    x = v_ = 0.0
    x_cable = None
    for i in range(300):
        t = i * 0.02
        if t >= 2.5 and x_cable is None:
            x_cable = x
        want = 0.8 if (t < 2.5 or wd is None or t - 2.5 < wd) else 0
        v_ += max(-2.5, min(2.5, (want - v_) / 0.1)) * 0.02
        x += v_ * 0.02
        if x > 4.2:
            break
    say('C1.6', f'watchdog {wd}: {"wall after " + format(t - 2.5, ".1f") + " s" if wd is None else format((x - x_cable) * 100, ".0f") + " cm after the cable"}')
say('C1.6', f"chip program on the laptop: {M.get('chip_node')}")

# C1.8 and C1.G18
hb = struct.pack('<IBBBBB', 0x03040000, 2, 12, 129, 4, 3)      # PX4 custom mode, quadrotor, PX4, armed, active, MAVLink 2
head = bytes([0xFD, len(hb), 0, 0, 0, 1, 1, 0, 0, 0])
crc = crc16(head[1:] + hb + bytes([50]))
frame = head + hb + struct.pack('<H', crc)
assert frame.hex(' ') == 'fd 09 00 00 00 01 01 00 00 00 00 00 04 03 02 0c 81 04 03 d3 32'    # the same bytes as pymavlink 2.4.50
say('C1.8', f'heartbeat {len(frame)} bytes: {frame.hex(" ")}; at 57,600 bit/s with 10 bits per byte {57600 / 10 / len(frame):.0f} per second, {1000 * len(frame) * 10 / 57600:.1f} ms each')
for k, x in M['cost'].items():
    say('C1.8', f"{k}: memory median {x['memory_mb'][len(x['memory_mb']) // 2]} MB, first message {x.get('first_message_after_s')}")

# Exercise
for k, x in RUNS.items():
    say('Sim', f'{k}: {x}') if isinstance(x, dict) else None
say('Sim', f'radio: scans 10 x 1.5 kB = 15 kB/s; camera 20: {math.ceil(20000 / 1500) * 1500 * 10 / 1000:.0f} + 15 kB/s, 30: {math.ceil(30000 / 1500) * 1500 * 10 / 1000:.0f} + 15 kB/s of 250')

# C1.5: the longest time without a new scan when 20% of the pieces are lost, from the recorded ages (a list of [number, age in ms])
for p in ('5%', '10%', '20%'):
    a = M['loss'][f'scan, best effort, {p}']['ages']
    at = [100 * i + ms for i, ms in a]
    gaps = [y - x for x, y in zip(at, at[1:])]
    say('C1.5', f'scan, best effort, {p} lost: longest time between two scans {max(gaps):.0f} ms, longer than 250 ms: {sum(g > 250 for g in gaps)} times in 30 s, median {sorted(gaps)[len(gaps) // 2]:.0f} ms')

# C1.7: the repaired safety stop. nan: no measurement. -inf: closer than the laser can measure (ROS REP 117). inf: nothing within reach
must_stop = lambda ranges, stop_at: not [r for r in ranges if not math.isnan(r)] or min(r for r in ranges if not math.isnan(r)) < stop_at
nan, inf = math.nan, math.inf
assert [must_stop(x, 0.6) for x in ([3.0, 2.9, 3.1], [3.0, 0.5, 3.1], [nan, 0.5, 3.1], [], [nan, nan], [-inf, 3.1], [0.0, 3.1], [inf, 3.1], [inf, inf])] == [False, True, True, True, True, True, True, False, False]

# C1.G11: ports of DDS
port = lambda d, p=None: (7400 + 250 * d, 7401 + 250 * d) if p is None else (7410 + 250 * d + 2 * p, 7411 + 250 * d + 2 * p)
assert port(101, 53)[1] < 32768 <= port(101, 54)[0] and port(232, 62)[1] <= 65535 < port(232, 63)[0]     # where the numbers 101 and 232 end
say('C1.G11', f'number 0: {port(0)}, first program {port(0, 0)}, second {port(0, 1)}; number 1: {port(1)}, {port(1, 0)}; number 42: {port(42)}, {port(42, 0)}; number 232: {port(232)}; program 120 of number 1: {port(1, 120)} = number 2 {port(2)}')

# C1.G13: the same average loss, single or in bursts
rnd = random.Random(7)


def whole_exact(n, loss, burst):
    """share of messages without a lost piece in the model of Gilbert (a good and a bad state); `burst` = mean length of a run of
    losses. The first piece must be good, and then n - 1 times the state must not change to bad."""
    return (1 - loss) * (1 - loss / (burst * (1 - loss))) ** (n - 1)


def whole(n, loss, burst, messages=20000):
    """the same by simulation, as a check"""
    leave = 1 / burst                              # probability to leave the bad state
    enter = loss * leave / (1 - loss)
    bad, ok = False, 0
    for _ in range(messages):
        hit = False
        for _ in range(n):
            bad = (rnd.random() >= leave) if bad else (rnd.random() < enter)
            hit |= bad
        ok += not hit
    return ok / messages


OUT['bursts'] = {str(k): round(100 * whole_exact(686, 0.001, k), 1) for k in (1, 10, 100)}
OUT['bursts_jpeg'] = {str(k): round(100 * whole_exact(45, 0.01, k), 1) for k in (1, 10, 100)}
for n, loss, N_ in ((686, 0.001, 6000), (45, 0.01, 20000)):
    for k in (1, 10, 100):
        assert abs(whole(n, loss, k, N_) - whole_exact(n, loss, k)) < 0.015, (n, loss, k)
say('C1.G13', f"0.1% loss, 686 pieces, mean burst 1, 10, 100: {OUT['bursts']}; 1% loss, 45 pieces: {OUT['bursts_jpeg']}")
for n, loss in ((686, 0.001), (45, 0.01)):                    # the formula for independent losses is too pessimistic for long groups, not for b = 1
    free = (1 - loss) ** n
    assert whole_exact(n, loss, 1) < free < whole_exact(n, loss, 10) < whole_exact(n, loss, 100)
    say('C1.G13', f'{n} pieces: independent {100 * free:.4f}%, groups of length 1 {100 * whole_exact(n, loss, 1):.4f}%')
# Linux 6.12, net/ipv4/ip_fragment.c: 4 MB for unfinished packets, a packet of 64 kB costs 129,736 bytes there, waiting time 30 s
room = 4 * 1024 * 1024 // 129736
full, rest = divmod(raw, 65507)                               # one raw picture: full packets of 64 kB and a short one with the rest
pieces = lambda size: math.ceil((size + 8) / 1480)            # a piece carries 1,480 bytes, the UDP head has 8
whole_full, whole_rest = 0.999 ** pieces(65507), 0.999 ** pieces(rest)
broken = 10 * (full * (1 - whole_full) + (1 - whole_rest))    # packets per second that lose a piece: 0.1% lost, independently
assert (full, rest) == (14, 4502)
say('C1.G13', f'Linux keeps {room} unfinished packets of 64 kB; ten raw pictures per second are {10 * (full + 1)} packets ({10 * full} full ones with {pieces(65507)} pieces, 10 short ones with {pieces(rest)}), {broken:.1f} of them lose a piece at 0.1% loss, full after {room / broken:.1f} s; entries stay 30 s')
assert room == 32

# C1.G14: four time stamps
t1, t2, t3, t4 = 100.000, 100.212, 100.213, 100.021
off, trip = ((t2 - t1) + (t3 - t4)) / 2, (t4 - t1) - (t3 - t2)
say('C1.G14', f'offset {1000 * off:.0f} ms, travel there and back {1000 * trip:.0f} ms, so the error is at most {500 * trip:.0f} ms; way there {1000 * (t2 - t1):.0f}, back {1000 * (t4 - t3):.0f}')

# C1.G16: damaged frames that nobody notices
rnd = random.Random(11)
N = 300000
kinds = {'one byte replaced': 0, 'two bytes swapped': 0, 'four bytes replaced': 0}
res = {k: dict(sum=0, sum16=0, crc=0, n=0) for k in kinds}
for k in res:
    for _ in range(N):
        body = bytearray(struct.pack('<Bhh', rnd.randrange(256), rnd.randrange(-1000, 1000), rnd.randrange(-2000, 2000)))
        good_sum, good_crc = sum(body) & 255, crc16(body)
        bad = bytearray(body)
        if k == 'one byte replaced':
            bad[rnd.randrange(5)] = rnd.randrange(256)
        elif k == 'two bytes swapped':
            i, j = rnd.sample(range(5), 2)
            bad[i], bad[j] = bad[j], bad[i]
        else:
            for i in rnd.sample(range(5), 4):
                bad[i] = rnd.randrange(256)
        if bad == body:
            continue
        res[k]['n'] += 1
        res[k]['sum'] += (sum(bad) & 255) == good_sum
        res[k]['sum16'] += sum(bad) == sum(body)              # a sum of the same width as the CRC
        res[k]['crc'] += crc16(bad) == good_crc
OUT['damage'] = res
for k, x in res.items():
    say('C1.G16', f"{k}: {x['n']:,} damaged frames, not noticed by the 8-bit sum {x['sum']:,} ({100 * x['sum'] / x['n']:.2f}%), by a 16-bit sum {x['sum16']:,}, by CRC-16 {x['crc']}")
say('C1.G16', f'frame 8 bytes: {pack(7, 0.3, -0.5).hex(" ")}; at 115,200 bit/s {115200 / 10 / 8:.0f} per second, {1000 * 80 / 115200:.2f} ms each; four random bytes: the CRC misses about 1 of {2**16:,}, the sum of five bytes has only {5 * 255 + 1:,} values')
json.dump(OUT, open(os.path.join(HERE, 'C1_part2_numbers.json'), 'w'), indent=1)
