"""How much of the results of the exercise A3_2_ten_centimetres is luck? 100 other sets of ten drives (SEED = 1 to 100), calculated
without Webots: constant speed, steps of 10 ms, and the noise, dust and delay of controllers/stop/tools.py.
First the ten drives of SEED = 0 are compared with the measurement in Webots, A3_part2_webots_results.json.

    python3 A3/A3_part2_hundred_sets.py
"""

import json, os, random, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
MEASURED = json.load(open(HERE + '/A3_part2_webots_results.json'))
START, STEP, BRAKES, TARGET = 1.20, 0.01, 2.0, 0.10


def measure(numbers, truth):
    value = truth + 0.035 + numbers.gauss(0, 0.015)
    if numbers.random() < 0.03:
        value -= numbers.uniform(0.15, 0.5)
    return round(value, 3)


def drive(seed, FILTER='none', WINDOW=1, OFFSET=0.0, DELAY=0.0, SPEED=0.5, check=False):
    """one drive: the gap at the end in mm, 0 after a crash. check: leave out values that are not possible"""
    numbers = random.Random(seed + 1000)
    before = [measure(numbers, START) for _ in range(67)]
    numbers, late, seen = random.Random(seed), before[61:], before[:61]
    gap = START
    while True:
        gap -= SPEED * STEP
        if gap < 0.002:
            return 0
        late.append(measure(numbers, gap))
        value = late.pop(0)
        if not check or 0.02 <= value <= 3.0:
            seen.append(value)
        last = seen[-WINDOW:]
        d = sum(last) / len(last) if FILTER == 'mean' else statistics.median(last) if FILTER == 'median' else last[-1]
        if d - OFFSET - SPEED * DELAY <= TARGET + SPEED**2 / (2 * BRAKES):
            break
    v = SPEED
    while v > 1e-9:  # the brake works in steps, too
        v = max(0.0, v - BRAKES * STEP)
        gap -= v * STEP
    return round(1000 * gap) if gap >= 0.002 else 0


def ten(seed, settings):
    s = [drive(10 * seed + i, **settings) for i in range(10)]
    return s, statistics.mean(s), statistics.stdev(s), s.count(0)


if __name__ == '__main__':
    names = 'nothing mean9 med9 mean41 med41 offset full fast cheat cheat_fast full41 full41_fast full41_faster range_nothing range_mean9 range_mean9_full mean9_full'
    for n in names.split():
        k = {a: b.strip('"') if isinstance(b, str) else b for a, b in MEASURED[n]['settings'].items()}
        k['check'] = n.startswith('range')
        same = sum(abs(a - b) <= 1 for a, b in zip(ten(0, k)[0], MEASURED[n]['stops']))
        sets = [ten(seed, k) for seed in range(1, 101)]
        q = lambda i, digits=0: ' / '.join(f'{sorted(s[i] for s in sets)[j]:.{digits}f}' for j in (0, 5, 50, 94, 99))
        crashes = sum(s[3] for s in sets), sum(s[3] > 0 for s in sets)
        single = [x for s in sets for x in s[0]]
        # the ranges of the README: from the 6th to the 95th of the sorted values, average and spread each for itself, rounded
        lo, hi = ([round(sorted(s[i] for s in sets)[j]) for i in (1, 2)] for j in (5, 94))
        inside = [[lo[i] <= s[i + 1] <= hi[i] for i in (0, 1)] for s in sets]
        print(f'     average {lo[0]} to {hi[0]}: {sum(a for a, _ in inside)} sets, spread {lo[1]} to {hi[1]}: {sum(b for _, b in inside)} sets, both: {sum(a and b for a, b in inside)} sets')
        print(f'{n:17s} {same:2d} of 10 as in Webots | smallest / 5% / middle / 95% / largest: average {q(1)}, spread {q(2)} | '
              f'one drive {min(single)} to {max(single)} | crashes {crashes[0]} of 1000, in {crashes[1]} sets')
