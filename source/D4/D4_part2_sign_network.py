"""The sign reader of the exercise with 32, 8 and 1 bit: memory, time, energy, accuracy.

    .venv/bin/python D4/D4_part2_sign_network.py test       the network files of the exercise on 10 x 6,000 test pictures (other random numbers than in the training), and their times (C)
    .venv/bin/python D4/D4_part2_sign_network.py train      10 trainings with other random numbers for decimal numbers and for 1 bit (about 2 minutes)
    .venv/bin/python D4/D4_part2_sign_network.py float32    the same 10 trainings with decimal numbers: do the answers change if the finished network calculates with 32 bits?
    .venv/bin/python D4/D4_part2_sign_network.py overlap    how many test pictures also stand in the training set, and how many arrows point up or down

Result: D4/D4_part2_sign_network.json. The C program is D4_part2_one_bit_laptop.c (one core of the laptop, Apple M5 Pro).

Times: the C program runs ten times and takes 40 measurements in each run. 'median' is the median of the ten medians. 'lowest' and 'highest' are the
fastest and the slowest of all 400 measurements, not of the ten medians.
The training calculates with 64-bit numbers (NumPy). The file float_network.bin of the exercise has 32 bits, and the C program calculates with 32."""

import json, os, re, struct, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start
import numpy as np
from D4_part2_sign_reader_training import data, fit, sgn, answers32, N

OUT = ROOT + '/D4/D4_part2_sign_network.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
FILES = ROOT + '/webots_exercises/D4_2_sign_reader/controllers/sign_reader'
sys.path.insert(0, FILES)


def save():
    text = json.dumps(J, indent=1)              # first the text, so that a mistake does not leave half a file
    open(OUT, 'w').write(text)


def test():
    import networks

    T = tempfile.mkdtemp(dir='/tmp/robotics/D4')
    subprocess.run(['clang', '-O3', '-mcpu=native', '-ffast-math', '-o', T + '/onebit', ROOT + '/D4/D4_part2_one_bit_laptop.c'], check=True)
    O = {k: networks.Ordinary(k).layers for k in ('float', 'int8')}
    right = {k: [] for k in ('float', 'int8', 'binary')}
    inC = {k: [] for k in ('32 bits', '8 bits', '1 bit')}
    times = {}                                  # new lists for every call, so that the command can be repeated
    for seed in range(2, 12):
        X, Y = data(6000, seed)
        P = np.packbits(X, 1)
        with open(T + '/test.bin', 'wb') as f:
            f.write(struct.pack('<I', len(X)) + np.hstack([Y[:, None].astype(np.uint8), P]).tobytes())
        for k, L in O.items():
            v = X * 2.0 - 1
            for i, (step, rows, b) in enumerate(L):
                v = v @ (np.array(rows, np.float64).T * step) + np.array(b)
                v = np.maximum(v, 0) if i < 2 else v
            right[k].append(int((v.argmax(1) == Y).sum()))
        t = subprocess.run([T + '/onebit', FILES, T + '/test.bin'], capture_output=True, text=True, check=True).stdout
        for k in inC:
            inC[k].append(int(re.search(f'network {k} +right (\\d+)', t)[1]))
        for m in re.findall(r'(?m)^(\S.*?) +median +([\d.]+) +lowest +([\d.]+) +highest +([\d.]+)', t):
            times.setdefault(m[0], []).append([float(x) for x in m[1:]])
        if seed == 2:
            print(t)
            # the binary network of the exercise itself, in Python, must give the same answers
            sys.modules.pop('sign_reader', None)
            B = networks.Binary(lambda x, w, n, th: n - (x ^ w).bit_count() >= th)
            right["binary"].append(int(sum(networks.ANSWERS.index(B(int.from_bytes(p.tobytes(), 'big'))) == y for p, y in zip(P, Y))))
    J['time'] = {k: dict(median=round(float(np.median([x[0] for x in v])), 3), lowest=min(x[1] for x in v), highest=max(x[2] for x in v)) for k, v in times.items()}
    J['computer'] = 'Apple M5 Pro, one core, 10 runs of the program with 40 measurements each; ' + time.strftime('%d %B %Y') + f'; load {os.getloadavg()[0]:.0f}'
    J['python'] = right
    J['C'] = {k: dict(right=v, percent=round(sum(v) / 600, 2), worst=round(min(v) / 60, 2), best=round(max(v) / 60, 2)) for k, v in inC.items()}
    J['bytes'] = {k: os.path.getsize(f'{FILES}/{k}_network.bin') for k in right}
    print(json.dumps({k: J[k] for k in ('time', 'python', 'C', 'bytes')}, indent=1))
    save()


def train():
    X, Y = data(30000, 1)
    Xt, Yt = data(6000, 2)
    X, Xt = X * 2.0 - 1, Xt * 2.0 - 1
    R = {'32 bits': [], '8 bits': [], '1 bit': [], '1 bit, rounded after training': []}
    for seed in range(10):
        m = fit([N * N, 128, 128, 3], 'float', X, Y, ep=15, lr=2e-3, seed=seed)
        R['32 bits'].append(m.acc(Xt, Yt))
        W = m.W
        m.W = [np.round(w / (abs(w).max() / 127)) * (abs(w).max() / 127) for w in W]
        R['8 bits'].append(m.acc(Xt, Yt))
        m.W, m.mode = W, 'binary'
        m.fwd(X[:4000], True) and [m.fwd(X[i : i + 512], True) for i in range(0, 20000, 512)]       # the scales are measured again
        R['1 bit, rounded after training'].append(m.acc(Xt, Yt))
        m = fit([N * N, 128, 128, 3], 'binary', X, Y, ep=15, lr=5e-3, seed=seed)
        R['1 bit'].append(m.acc(Xt, Yt))
        J['train'] = {k: dict(all=[round(100 * a, 2) for a in v], mean=round(100 * float(np.mean(v)), 2), worst=round(100 * min(v), 2), best=round(100 * max(v), 2)) for k, v in R.items()}
        print(seed, {k: v['all'][-1] for k, v in J['train'].items()}, flush=True)
        save()


def float32():
    X, Y = data(30000, 1)
    Xt, Yt = data(6000, 2)
    X, Xt = X * 2.0 - 1, Xt * 2.0 - 1
    R = []
    for seed in range(10):
        m = fit([N * N, 128, 128, 3], 'float', X, Y, ep=15, lr=2e-3, seed=seed)
        a, b = m.fwd(Xt)[0].argmax(1), answers32(m, Xt)
        R.append(dict(percent_64=round(100 * float((a == Yt).mean()), 2), percent_32=round(100 * float((b == Yt).mean()), 2), other_answers=int((a != b).sum())))
        print(seed, R[-1], flush=True)
    J['float32'] = R
    save()


def overlap():
    import D4_part2_sign_reader_training as S

    X, Y = data(30000, 1)
    known, vertical, old = {p.tobytes() for p in np.packbits(X, 1)}, [0], S.draw

    def draw(pts, r, **k):
        vertical[0] += int(abs(pts[0][0]) < 1e-9)                     # the tip lies above or below the middle: this arrow points up or down
        return old(pts, r, **k)

    S.draw, same, empty, no_arrow = draw, 0, 0, 0
    for seed in range(2, 12):
        X, Y = data(6000, seed)
        q = np.array([p.tobytes() in known for p in np.packbits(X, 1)])
        same, empty, no_arrow = same + int(q.sum()), empty + int((~X[q].any(1)).sum()), no_arrow + int((Y[q] == 2).sum())
    S.draw = old
    J['overlap'] = dict(test_pictures=60000, arrows_up_or_down=vertical[0], also_in_training=same, of_these_neither_left_nor_right=no_arrow, of_these_empty=empty)
    print(J['overlap'])
    save()


if __name__ == '__main__':
    for a in sys.argv[1:] or ('test', 'train', 'float32', 'overlap'):
        dict(test=test, train=train, float32=float32, overlap=overlap)[a]()
