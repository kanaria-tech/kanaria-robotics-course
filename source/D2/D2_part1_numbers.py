"""Every number of D2, part 1 that is calculated by hand on a slide, and the measured numbers in one list.

    python3 D2/D2_part1_numbers.py

The measured numbers come from the .json files, which D2_part1_table_learning.py, D2_part1_deep_rl.py, D2_part1_comparisons_and_offline.py,
D2_part1_world_model_many.py, D2_part1_half_dog_learns_to_walk.py, D2_part1_half_dog_other_worlds.py, D2_part1_deeper_numbers.py and D2_part1_extra_checks.py write."""

import json, math, os
from statistics import NormalDist, median

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(f'{HERE}/D2_part1_{n}.json'))
say = lambda *a: print(*a)

say('--- the weak arm')
T = 1.2 * 9.81 * 0.30
say(f'gravity is stronger than 2 Nm between {math.degrees(math.asin(2 / T)):.1f} and {180 - math.degrees(math.asin(2 / T)):.1f} deg; holding 20 deg needs {T * math.sin(math.radians(20)):.2f} Nm (the arm has only -2, 0 and +2, so it can only stay near it), 45 deg {T * math.sin(math.radians(45)):.2f} Nm')
say(f'torque to hold it level {T:.3f} Nm; 2 Nm balance gravity at {math.degrees(math.asin(2 / T)):.1f} deg from the bottom; inertia {0.1067 * 1.2:.4f} kg m2')
say(f'top: within {90 - math.degrees(math.asin(0.87)):.1f} deg; reward "top": within {90 - math.degrees(math.asin(0.94)):.1f} deg; cells 36 x 25 = {36 * 25}, x 3 = {36 * 25 * 3}; a cell is 10 deg and {22 / 25:.2f} rad/s')
say(f'a round: 120 x 0.05 = {120 * 0.05} s; 1,000 rounds = {1000 * 6 / 60} min; decisions {1000 * 120:,}; one minute = {60 / 0.05:.0f} decisions')
say('--- patience')
for g in (0.5, 0.8, 0.95, 0.99):
    say(f'gamma {g}: horizon {1 / (1 - g):.0f} steps = {0.05 / (1 - g):.2f} s; weight of a reward 1 s (20 steps) after the first one {g**20:.3f}; 0.25 s (5 steps) after it {g**5:.3f}')
say('--- one step of learning (round 501, 0.80 s)')
news = -1.00 + 0.95 * -6.95
say(f'news {news:.2f}; new value {-7.88 + 0.20 * (round(news, 2) + 7.88):.3f}')
say(f'on the board: news {-0.5 + 0.9 * -4:.2f}, new {-5 + 0.5 * (-0.5 + 0.9 * -4 + 5):.2f}')
say('--- the walking study (Rudin et al.)')
d = 1500 * 4096 * 24
say(f'decisions of one update {4096 * 24:,}; all {d:,}; seconds {d * 0.02:,.0f}; days {d * 0.02 / 86400:.1f}; practice per minute of computing {d * 0.02 / 86400 / 20:.1f} days; policy {1 / 0.02:.0f} Hz, inner loop {1 / 0.005:.0f} Hz')
say('--- tables that are too large')
for n, t in ((2, 'arm'), (6, 'six angles'), (12, 'six angles and speeds'), (78, 'humanoid')):
    s = 10.0**n / 1000
    say(f'{t}: 10^{n} cells, once each at 1,000 per second: {s:.3g} s = {s / 60:.3g} min = {s / 31557600:.3g} years')
say(f'3^12 = {3**12:,}; weights 3-64-64-3: {3 * 64 + 64 + 64 * 64 + 64 + 64 * 3 + 3:,}; model 4-48-48-2: {4 * 48 + 48 + 48 * 48 + 48 + 48 * 2 + 2:,}; half dog 4 x 11 = {4 * 11}')
say('--- advantage and policy gradient')
say(f'-0.40 + 0.95 x (-5.0) - (-6.0) = {-0.40 + 0.95 * -5.0 + 6.0:.2f}; two throws: {0.3 * 0.4:.2f} and {-0.3 * -0.4:.2f}, average {(0.3 * 0.4 + 0.3 * 0.4) / 2:.2f}')
say(f'planning: 400 x 36 x 20 = {400 * 36 * 20:,} calls per second')
say('--- check yourself')
say(f'1: {0.5 * 9.81 * 0.40:.2f} Nm, stops at {math.degrees(math.asin(1.5 / (0.5 * 9.81 * 0.40))):.0f} deg; 2: {-5 + 0.5 * (-1 + 0.9 * -4 + 5):.2f}; 3: {1 / (1 - 0.98):.0f} steps = {0.02 / (1 - 0.98):.0f} s; 5: {10 * 2048 * 24 * 0.02:,.0f} s = {10 * 2048 * 24 * 0.02 / 3600:.1f} h')
say('--- how many runs (Go deeper D2.G14)')


def wilson(k, n, c=0.95):
    z = NormalDist().inv_cdf(0.5 + c / 2)
    p = k / n
    m = (p + z * z / 2 / n) / (1 + z * z / n)
    h = z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n)
    return m - h, m + h


for k, n in ((4, 5), (5, 5), (8, 10), (23, 30), (24, 30), (30, 30), (80, 100), (12, 12)):
    a, b = wilson(k, n)
    say(f'{k} of {n}: 95% interval {100 * a:.0f}% to {100 * b:.0f}%')
p = 23 / 30
say(f'if 23 of 30 is the true share: five runs, all good {p**5:.2f}; at least four good {p**5 + 5 * p**4 * (1 - p):.2f}; at most two good {sum(math.comb(5, i) * p**i * (1 - p)**(5 - i) for i in range(3)):.2f}')
say('--- shift of the reward: c / (1 - gamma) =', round(1 / (1 - 0.95), 6))
say('--- PPO, an action that was twice as likely: ', [(r, A, round(min(r * A, min(1.2, max(0.8, r)) * A), 3)) for A in (1, -1) for r in (0.5, 0.8, 1.0, 1.2, 1.5)])

say('\n=== measured')
R = J('table_learning')
for k in R:
    if isinstance(R[k], dict) and 'good' in R[k]:
        q = R[k]
        f = sorted(x for x in q['first'] if x is not None)
        say(f"table {k:7s} learned {q['good']}/{q['n']}, reached once {q['reached']}, first {f and (f[0], f[len(f) // 2], f[-1])} min, spinners {q['spin']}, numbers that are no longer the start value {median(q['changed']):.0f}")
say('patience', {k: v['good'] for k, v in R['pat'].items()})
for k, q in J('extra_checks')['tried'].items():
    say(f"start value {k}: numbers of the table (cell and action) that were tried at least once, middle of 50 arms {q['tried']:.0f}, {q['least']} to {q['most']}")
R = J('deep_rl_results')
for k, q in R.items():
    say(f"{k:22s} reached {q['reached']}/{q['arms']}  median {q['median']:.1f} ({q['low']} to {q['high']})  at the end {q['end_ok']}/{q['arms']}  turning more than 1.6 times in the last test: {sum(t > 1.6 for t in q['turns'])}")
R = J('comparisons_and_offline')
say('comparisons', {k: v['good'] for k, v in R['pref'].items()})
for k, q in R['off'].items():
    say('recordings', k, {a: q[a][1] if isinstance(q[a], list) else round(q[a], 1) for a in ('normal', 'careful', 'copy', 'seen', 'promised')})
say('a good arm really collects', [round(v, 1) for v in R['true_return']])
R = J('world_model_many')
for k, q in R.items():
    say('model', k, 's: stand', q['stands'], 'of', q['arms'], 'error after 0.5, 1, 2 s', [round(q['err'][i], 1) for i in (9, 19, 39)], '90% below', [round(q['q90'][i], 1) for i in (9, 19, 39)])
R = J('half_dog_results')
for k, q in R.items():
    f = sorted(x['first'] for x in q if x['first'])
    v = sorted(x['end_speed'] for x in q)
    say('half dog', k, 'walk', sum(x['walks'] for x in q), 'of', len(q), 'speed', round(v[0], 2), round((v[5] + v[6]) / 2, 2), round(v[-1], 2), '0.5 m/s after', f and (round(f[0]), round((f[5] + f[6]) / 2), round(f[-1])), 'min; practice', round(min(x['minutes'][-1] for x in q)), 'to', round(max(x['minutes'][-1] for x in q)))
for k, q in J('half_dog_other_worlds').items():
    say('  ', k, q['walk'], 'of', q['of'])
R = J('deeper_numbers')
for k in ('td', 'shaping', 'gradient', 'stitch', 'plan', 'swing'):
    say(k, json.dumps(R[k])[:1500])
say('extra checks', json.dumps(J('extra_checks'))[:3000])
