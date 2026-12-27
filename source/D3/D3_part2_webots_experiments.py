import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re, json

sys.path.insert(0, (ROOT + '/C6'))
import C6_shared_webots_batch as batch

B = ROOT + '/webots_exercises/D3_2_honest_test'
src = open(B + '/controllers/buyer/buyer.py').read()


def st(own=None, tests=None, trials=40, extra=()):
    s = src.replace('TRIALS = 20', 'TRIALS = %d' % trials)
    s = s.replace('TESTS = ["standard"]', 'TESTS = %s' % json.dumps(tests or ['own']))
    if own:
        s = s.replace('        pass  ', '        ' + own + '  ')
    for a, b in extra:
        assert a in s, a
        s = s.replace(a, b)
    return s


V = {f'own light {l}': st(f'scene.light = {l}') for l in (0.3, 0.2, 0.1)}
V |= {f'own turn {l}': st(f'scene.camera_turn = {l}') for l in (3, 10, 15, 25)}
V['own green'] = st('scene.put("green", scene.anywhere()); scene.word = "green"')
V['own all'] = st(
    'scene.put("red", scene.anywhere()); scene.put("blue", scene.anywhere()); scene.put("orange", scene.anywhere()); scene.put("green", scene.anywhere()); scene.word = scene.random.choice(["red", "blue"]); scene.light = scene.random.uniform(0.4, 1.3)'
)
V['trials 5'] = st(tests=['stranger'], trials=5)
V['trials 10'] = st(tests=['stranger'], trials=10)
V['trials 20'] = st(tests=['stranger'], trials=20)
V['trials 100'] = st(tests=['stranger'], trials=100)
V['close 8'] = st(tests=['standard'], extra=[('CLOSE = 15', 'CLOSE = 8')])
V['close 5'] = st(tests=['standard'], extra=[('CLOSE = 15', 'CLOSE = 5')])
V['matrix 20'] = st(tests=["standard", "moved", "word", "light", "stranger", "camera"], trials=20)
V['0 as delivered'] = src
if __name__ == '__main__':
    ks = [k for k in V if any(k.startswith(a) for a in sys.argv[1:])]
    R = batch.run(B, 'buyer/buyer.py', 'honest_test.wbt', [(k, V[k]) for k in ks])
    f = ROOT + '/D3/D3_part2_webots_results.json'
    import os

    J = json.load(open(f)) if os.path.exists(f) else {}
    J.update(R)
    json.dump(J, open(f, 'w'), indent=0)
