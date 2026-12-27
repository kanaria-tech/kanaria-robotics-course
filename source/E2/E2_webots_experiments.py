import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re

sys.path.insert(0, (ROOT + '/C6'))
import C6_shared_webots_batch as batch

B = ROOT + '/webots_exercises/E2_after_you'
src = open(B + '/controllers/library_cart/library_cart.py').read()


def st(**k):
    s = src
    f = k.pop('fn', None)
    for n, v in k.items():
        s, c = re.subn(rf'(?m)^{n} = (\S+)( *)(#.*)$', lambda m: f'{n} = {v!r}  {m.group(3)}', s)
        assert c == 1, n
    if f:
        s, c = re.subn(r'(?m)^    room = .*\n    return .*$', lambda m: f, s)
        assert c == 1
    return s


BEST = '    room = 1.2 * (1.3 if ahead > 0 else 1.0)\n    return max(0, 1 - gap / room) * 1.5 * speed ** 2'
V = {
    '1 boxes': st(),
    '2 polite 1': st(POLITE=1),
    '2 polite 3': st(POLITE=3),
    '2 polite 10': st(POLITE=10),
    '3 excuse': st(POLITE=10, EXCUSE_ME=True),
    '4 announce 5': st(POLITE=1, ANNOUNCE=5.0),
    '4 announce 2': st(POLITE=1, ANNOUNCE=2.0),
    '5 left 4': st(POLITE=1, ANNOUNCE=4.0, SIDE='left'),
    '5 right 4': st(POLITE=1, ANNOUNCE=4.0),
    '6 own': st(POLITE=2, fn=BEST),
}
if __name__ == '__main__':
    ks = [k for k in V if not sys.argv[1:] or any(k.startswith(a) for a in sys.argv[1:])]
    batch.run(B, 'library_cart/library_cart.py', 'after_you.wbt', [(k, V[k]) for k in ks], end=r'Comfort')
