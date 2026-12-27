import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re, subprocess

P = ROOT + '/webots_exercises/E3_guardian/controllers/guardian'
src = open(P + '/guardian.py').read()
for line in ('from panel_setup import panel\n', 'panel.use(globals())', '    panel.show(**lane.now())\n'):   # no control panel here
    assert src.count(line) == 1, line
    src = src.replace(line, '')
src = src.replace('panel.result(**lane.report())', 'lane.report()')


def st(**k):
    s = src
    for n, v in k.items():
        s, c = re.subn(rf'(?m)^{n} = [^#\n]*', lambda m: f'{n} = {v!r}  ', s)
        assert c == 1, n
    return s


G = dict(RULE='braking', REACTION=0.25)
V = {
    '1 none': {},
    **{f'2 field {f}': dict(RULE='field', FIELD=f) for f in (0.5, 1.0, 1.5, 2.0, 3.0)},
    '3 no reaction': dict(RULE='braking'),
    '3b reaction': G,
    '4 random none': dict(DRIVER='random'),
    '4 full none': dict(DRIVER='full speed'),
    '4 random': dict(G, DRIVER='random'),
    '4 full': dict(G, DRIVER='full speed'),
    '5 frozen': dict(G, TROUBLE='frozen sensor'),
    '5b watchdog': dict(G, TROUBLE='frozen sensor', MAX_AGE=0.4),
    '6 wet': dict(G, TROUBLE='wet floor'),
    '6b wet': dict(G, TROUBLE='wet floor', BRAKES=0.5),
    '7 blind': dict(G, TROUBLE='blind doors'),
    **{f'7 blind {d}': dict(G, TROUBLE='blind doors', DOOR_SPEED=d) for d in (1.2, 1.0, 0.8, 0.6)},
    '7c limit without need': dict(G, DOOR_SPEED=0.6),
}
if __name__ == '__main__':
    for n, k in V.items():
        if sys.argv[1:] and not any(n.startswith(a) for a in sys.argv[1:]):
            continue
        r = subprocess.run(
            [sys.executable, '-c', st(**k)],
            cwd=P,
            env={'PYTHONPATH': (ROOT + '/E3/E3_fake_webots:') + P, 'PYTHONDONTWRITEBYTECODE': '1'},
            capture_output=True,
            text=True,
            timeout=60,
        )
        print('##', n, '|', re.sub(r'(?s)^.*?each\.\n', '', r.stdout).replace('End of the report.\n', ''), r.stderr[-400:])
