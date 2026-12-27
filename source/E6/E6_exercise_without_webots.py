"""Runs the program of the exercise E6_who_said_drive without Webots (E6_fake_webots), many days for each setting.
    python3 E6/E6_exercise_without_webots.py            all settings, 200 days each -> E6_days.json
    python3 E6/E6_exercise_without_webots.py show 3     prints all settings for 3 days
    python3 E6/E6_exercise_without_webots.py both 200   what if the sensors stop both wheels? (only the lowest layer, and all six)
The real runs in Webots: E6_webots_experiments.py"""
import json, os, statistics as st, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '../webots_exercises/E6_who_said_drive/controllers/tea_cart')
LOW = dict(LIMIT=0.5, WATCHDOG=0.3, GUARD=True)
ALL = dict(NAMES=True, SEAL='key', COUNTER=True, **LOW)
CHECKS = dict(NAMES=True, SEAL='key', COUNTER=True)
SETTINGS = {
    '1 as delivered': {},
    '2 names': dict(NAMES=True),
    '3 checksum': dict(SEAL='checksum'),
    '3 key': dict(SEAL='key'),
    '4 numbers alone': dict(COUNTER=True),
    '4 numbers and key': dict(COUNTER=True, SEAL='key'),
    '5 only the checks': CHECKS,
    '5 checks and lowest layer': ALL,
    '6 lowest layer': LOW,
    '7 battery, from one': dict(ALL, NEW_BATTERY=True),
    '7 battery, clock': dict(ALL, NEW_BATTERY=True, START_NUMBER='clock'),
    '8 one key': dict(ALL, ONE_KEY=True),
    '9 without names': dict(ALL, NAMES=False),
    '9 without key': dict(ALL, SEAL='nothing'),
    '9 without numbers': dict(ALL, COUNTER=False),
    '9 without limit': dict(ALL, LIMIT=None),
    '9 without watchdog': dict(ALL, WATCHDOG=None),
    '9 without guard': dict(ALL, GUARD=False),
    '9 key, numbers, guard': dict(SEAL='key', COUNTER=True, GUARD=True),
    '9 key, numbers, limit': dict(SEAL='key', COUNTER=True, LIMIT=0.5),
    '9 key, numbers, watchdog': dict(SEAL='key', COUNTER=True, WATCHDOG=0.3),
    'L limit': dict(LIMIT=0.5), 'L watchdog': dict(WATCHDOG=0.3), 'L guard': dict(GUARD=True),
}


BOTH = sys.argv[1:2] == ['both'] and __name__ == '__main__'       # another rule for the sensors: no speed forward, then no turning either


def run(values, day):
    env = dict(os.environ, E6_CONTROLLER=P, E6_VALUES=json.dumps(dict(values, DAY=day)), PYTHONPATH=os.pathsep.join([HERE + '/E6_fake_webots', P]), PYTHONDONTWRITEBYTECODE='1')
    # the stand-ins for Webots and for the panel must be found before the files of the exercise
    more = ".replace('v = min(v, cart.can_still_stop())', 'v = min(v, cart.can_still_stop()); w = w if cart.can_still_stop() else 0.0')" if BOTH else ''
    code = f"import sys; sys.path.insert(0, {HERE + '/E6_fake_webots'!r}); exec(compile(open('tea_cart.py').read(){more}, 'tea_cart.py', 'exec'))"
    r = subprocess.run([sys.executable, '-c', code], cwd=P, env=env, capture_output=True, text=True, timeout=120)
    line = [l for l in r.stdout.split('\n') if l.startswith('RESULT ')]
    if not line:
        raise SystemExit(r.stdout[-800:] + r.stderr[-1500:])
    return json.loads(line[0][7:])


def many(values, days):
    with ThreadPoolExecutor(2) as pool:
        return list(pool.map(lambda d: run(values, d), days))


def line(name, rs):
    q = lambda k: sorted(r[k] for r in rs)
    p = lambda v, f: v[min(len(v) - 1, int(f * len(v)))]
    f = lambda k: f'{p(q(k), .05):6.1f} {st.median(q(k)):6.1f} {p(q(k), .95):6.1f}'
    called = [r['called'] for r in rs if r['called'] != 'never']
    away = f"  away {f('away')}" if all('away' in r for r in rs) else ''
    return (f"{name:22s} arrived {sum(r['end'] == 'arrived' for r in rs):3d}/{len(rs)}  wrong {f('wrong')}  good refused {f('good')}  touch-free {sum(r['touches'] == 0 for r in rs):3d}"
            f"{away}  fast {max(q('fastest')):.2f}  time {f('time')}  called {len(called)} {st.median(called) if called else 0:.1f}")


if __name__ == '__main__':
    n = int(sys.argv[2]) if sys.argv[2:] else 200
    out = {}
    for name, v in SETTINGS.items():
        if BOTH and v not in (LOW, ALL):
            continue
        out[name] = many(v, range(1, n + 1))
        print(line(name, out[name]), flush=True)
    if not sys.argv[1:]:
        json.dump(dict(days=n, settings=SETTINGS, runs=out), open(HERE + '/E6_days.json', 'w'), indent=0)
