"""Numbers of the main slides that C2_part2_numbers.py does not calculate: training of the cart, speed and delay, luck, push test.
Use: python3 C2/C2_part2_main_numbers.py        writes C2/C2_part2_main_numbers.json, about 1 minute"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import json
from C2_part2_cart import *

out = {}
b, g, G, m, W, A = tries((2, 2), (1, 1), (0, 0))
X, U, t, dead, far, V = drive(*g, *PRACTICE)
out['winner'] = dict(kp=g[0], kd=g[1], time=b, past_goal_cm=(far - GOAL) * 100, top_speed=V.max(), arrives=int((m < 5).sum()), crashes=int((m == 9).sum()), late=int((m == 6).sum()))
o = np.argsort(m)
out['test world, winner'] = [drive(*g, *w)[2] for w in TEST]
out['test world, 20 best pairs: parcels delivered'] = [int(sum(drive(*G[k], *w)[2] < 5 for w in TEST)) for k in o[:20]]
print(out)
q = drive(*g, *TEST[0], stop=False)
out['winner in the test world, empty cart'] = dict(top_speed=q[5].max(), furthest=q[4], old_news_cm=q[5].max() * 5)
# which single difference is enough to make the winner fail with the empty cart?
for n, w in {'friction 2 N': (2, 2, 0, 1), 'delay 50 ms': (2, 1, 0.05, 1), 'motor 85%': (2, 1, 0, 0.85), 'parcel 1 kg': (3, 1, 0, 1), 'parcel 6 kg': (8, 1, 0, 1)}.items():
    a = drive(*g, *w, stop=False)
    print('one difference:', n, 'furthest', round(a[4], 3), 'arrives', drive(*g, *w)[2])
    out['one difference: ' + n] = [a[4], drive(*g, *w)[2]]
# our short model against Webots for the settings of the exercise
S = {'1': ((2, 2), (1, 1), (0, 0)), '3': ((2, 2), (2, 2), (0.05, 0.05)), '4': ((2, 8), (1, 1), (0, 0)), '5': ((2, 8), (2, 2), (0.05, 0.05)), '6': ((1, 40), (0, 10), (0, 0.3))}
for k, w in S.items():
    b, g, *_ = tries(*w)
    r = [round(drive(*g, *z)[2], 2) for z in TEST]
    print('experiment', k, round(b, 2), [round(x) for x in g], r)
    out['experiment ' + k] = [b, *g, r]
# luck: 200 start numbers
for k in ('1', '3', '4', '5'):
    c, tm = [], []
    for seed in range(200):
        b, g, *_ = tries(*S[k], seed=seed)
        r = np.array([drive(*g, *z)[2] for z in TEST])
        c.append(int((r < 5).sum()))
        tm.append(r[r < 5].mean() if (r < 5).any() else np.nan)
    h = np.bincount(c, minlength=7)
    out['200 start numbers, experiment ' + k] = dict(delivered=h.tolist(), time=float(np.nanmedian(tm)))
    print('200 start numbers, experiment', k, 'how often 0..6 parcels:', h, 'median time', round(float(np.nanmedian(tm)), 2))
json.dump(out, open(ROOT + '/C2/C2_part2_main_numbers.json', 'w'), indent=1, default=float)
