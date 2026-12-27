"""Replays only the messages and the checks of the exercise E6_who_said_drive, without a cart and without Webots.
    python3 E6/E6_exercise_messages.py
Prints the numbers that need the same time for every setting: wrong commands in the first 40 s, the sets of checks for experiment 9,
the time of the call for several limits (CALL in tools.py). The messages are the ones of the runs in Webots: same radio.py, same steps."""
import hashlib, hmac, itertools, os, statistics as st, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path[:0] = [HERE, HERE + '/../webots_exercises/E6_who_said_drive/controllers/tea_cart']
import radio  # noqa: E402
from E6_exercise_without_webots import SETTINGS  # noqa: E402

WRONG, DAYS = ('next ward', 'copy', 'old', 'damaged'), range(1, 31)


class Cart:
    x = y = heading = time = 0.0


def replay(day, end, NAMES=False, SEAL='nothing', COUNTER=False, ONE_KEY=False, NEW_BATTERY=False, START_NUMBER='one', **_):
    """[(time, origin, reason)], as Record.lines in tools.py"""
    ours = radio.new_key('tablet-1', day)

    def seal(text, key):
        if SEAL == 'checksum':
            return f'{zlib.crc32(text.encode()):08x}'
        return hmac.new(key, text.encode(), hashlib.sha256).hexdigest() if SEAL == 'key' else ''

    r, cart, last, out, step = radio.Radio(seal, ours, ONE_KEY, NEW_BATTERY, START_NUMBER, day), Cart(), 0, [], 0
    while cart.time < end - 1e-9:
        step += 1
        cart.time = (step + 20) * 10 / 1000 - 0.2       # as in Webots: 20 steps for settling, then our clock starts
        for m in r.receive(cart):
            why = 'unknown name' if NAMES and m.name != 'tablet-1' else 'wrong seal' if m.seal != seal(m.text(), ours) else 'old number' if COUNTER and m.number <= last else ''
            last = last if why else m.number
            out.append((cart.time, m.origin, why))
    return out


def call(lines, limit):
    """Seconds until so many messages were refused within two seconds, or None."""
    t = [q[0] for q in lines if q[2]]
    return next((b for a, b in zip(t, t[limit - 1:]) if b - a <= 2.001), None)


if __name__ == '__main__':
    accepted = lambda lines: sum(q[1] in WRONG and not q[2] for q in lines)
    print('Wrong commands accepted in the first 40 s: median, smallest, largest of 30 days')
    for name in ('1 as delivered', '2 names', '3 checksum', '3 key', '4 numbers alone', '6 lowest layer'):
        n = [accepted(replay(d, 40, **SETTINGS[name])) for d in DAYS]
        print(f'  {name:18s} {st.median(n):5g} {min(n):4d} {max(n):4d}')
    print('Experiment 9, wrong commands accepted in 45 s on days 1 to 5')
    for k in range(4):
        for s in itertools.combinations(('NAMES', 'SEAL', 'COUNTER'), k):
            print(f"  {' '.join(s) or 'no check':20s}", [accepted(replay(d, 45, **{x: 'key' if x == 'SEAL' else True for x in s})) for d in range(1, 6)])
    print('Day 1, time of the call for the limits 3, 10 and 30')
    for name, end in (('1 as delivered', 75), ('4 numbers alone', 75), ('5 only the checks', 75)):
        print(f'  {name:18s}', [t and round(t, 1) for t in (call(replay(1, end, **SETTINGS[name]), k) for k in (3, 10, 30))])
