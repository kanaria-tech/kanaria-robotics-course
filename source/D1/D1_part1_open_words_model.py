"""A real open-vocabulary detector on our own rendered breakfast table (lecture D1, part 1, topic D1.6).

    python3 D1/D1_part1_open_words_model.py render            pictures and true masks (MuJoCo, packages of requirements.txt)
    <other python> D1/D1_part1_open_words_model.py ask        asks the two networks, writes D1_part1_open_words.json and .npz

"ask" needs torch and transformers. They are not in requirements.txt, because only this script uses them. We used an own
environment: uv venv -p 3.12 v; uv pip install -p v/bin/python torch==2.16.0 transformers==5.27.1 pillow scipy
Networks (weights are downloaded once from huggingface.co, 0.8 GB):
  OWLv2 base/16 ensemble   google/owlv2-base-patch16-ensemble   Apache License 2.0   words in, boxes with scores out
  SAM 2.1 tiny             facebook/sam2.1-hiera-tiny           Apache License 2.0   box in, mask out
Run on 26 December 2026 on an Apple M-series laptop, processor only. The figures read the json and npz files, so they can be drawn without the networks."""

import json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP = os.environ.get('D1_WORDS', '/tmp/robotics/D1/words/')
OUT = ROOT + '/D1/D1_part1_open_words'
OWL = ('google/owlv2-base-patch16-ensemble', 'cfd3195ba4ea9592eec887ded089f4c08eff231d')
SAM = ('facebook/sam2.1-hiera-tiny', 'de431c4043854a71d8101e17995dfe596bf101a5')
N = 40  # random tables
W, H = 1280, 960
# what a person would say, and the bodies in the scene for which this is right
ASK = {
    'a cup': ['mug', 'mug2'],
    'a red cup': ['mug'],
    'a white cup': ['mug2'],
    'an orange': ['orange'],
    'a banana': ['banana'],
    'a can': ['can'],
    'a cereal box': ['cereal'],
    'something to eat': ['orange', 'banana', 'cereal'],
}
ABSENT = ['scissors', 'a fork', 'a toothbrush', 'a phone', 'a book', 'a wine glass', 'an elephant', 'a teapot']
TURKISH = {'fincan': ['mug', 'mug2'], 'kupa': ['mug', 'mug2'], 'bardak': ['mug', 'mug2'], 'portakal': ['orange'], 'muz': ['banana'], 'kutu': ['cereal', 'sugar']}
OTHER = ['the cup to the left of the can', 'the cup to the right of the can', 'the cup next to the banana', 'a mug', 'a tin can', 'a box', 'a bowl', 'a glass', 'the handle of the cup', 'the handle of the red cup']


def render():
    sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
    import start
    from D1_shared_table_scene import Scene, breakfast, NAMES, EYE, TGT, mujoco, np, cv2, quat, rz

    os.makedirs(TMP, exist_ok=True)
    R = dict(mug=0.075, mug2=0.075, cereal=0.09, can=0.04, orange=0.04, banana=0.11, sugar=0.05)

    def save(name, sp, eye, tgt):
        S = Scene(W, H, 44, ss=2, spec=sp)
        S.look(eye, tgt)
        im = S.rgb((198, 210, 219))
        z, bid, _ = S.raw()
        lab = np.zeros(bid.shape, np.uint8)
        for i, n in enumerate(NAMES):
            lab[bid == S.bid(n)] = i + 1
        cv2.imwrite(f'{TMP}{name}.png', im[..., ::-1])
        P = S.P
        np.savez_compressed(f'{TMP}{name}.npz', lab=lab, z=z.astype(np.float32), names=np.array(NAMES), cam=np.array([P.c, P.r, P.u, P.f]), k=P.k, pos=np.array([S.d.xpos[S.bid(n)] for n in NAMES]))
        S.R.r.close()

    save('table', breakfast(mujoco.MjSpec()), EYE, TGT)
    for s in range(N):
        r = np.random.default_rng(500 + s)
        sp = breakfast(mujoco.MjSpec())
        while True:
            p = {n: np.r_[r.uniform(-0.38, 0.38), r.uniform(-0.22, 0.28)] for n in NAMES}
            if all(np.linalg.norm(p[a] - p[b]) > R[a] + R[b] for a in NAMES for b in NAMES if a < b):
                break
        for b in sp.bodies:
            if b.name in p:
                b.pos = [*p[b.name], 0]
                b.quat = quat(rz(r.uniform(-3.14, 3.14)))
        a, d, h = r.uniform(-0.9, 0.9), r.uniform(0.72, 0.95), r.uniform(0.42, 0.75)
        save(f'random{s:02d}', sp, np.array([d * np.sin(a), 0.02 - d * np.cos(a), h]), TGT)
    printed(Scene, breakfast, NAMES, EYE, TGT, mujoco, np, cv2, quat, rz)
    print(N + 2, 'pictures in', TMP)


def printed(Scene, breakfast, NAMES, EYE, TGT, mujoco, np, cv2, quat, rz):
    """the same table, but a green cup is printed on the front of the cereal box (warped into the picture; the depth stays flat)"""
    from room import g, mesh
    from D1_shared_table_scene import cupm

    sp = mujoco.MjSpec()
    cupm(sp, 'cupg')
    g(sp.worldbody, meshname='cupg', rgba=(0.20, 0.55, 0.34, 1), quat=quat(rz(-0.5)))
    A = Scene(900, 900, 20, ss=2, spec=sp)
    A.look((0, -0.50, 0.16), (0.008, 0, 0.045))
    cup = A.R.frame()
    al = cup[..., 3:4] / 255.0
    art = np.full((1250, 800, 3), (250, 244, 226), np.float32)
    art[60:210, 60:740] = (228, 87, 46)
    art[1040:1190, 60:740] = (16, 128, 158)
    s = 640
    c2, a2 = cv2.resize(cup[..., :3].astype(np.float32), (s, s)), cv2.resize(al.astype(np.float32), (s, s))[..., None]
    y, x = 300, 80
    art[y : y + s, x : x + s] = art[y : y + s, x : x + s] * (1 - a2) + c2 * a2
    S = Scene(W, H, 44, ss=2)
    S.look(EYE, TGT)
    im = S.rgb((198, 210, 219))
    z, bid, _ = S.raw()
    R, p0 = rz(0.35), np.array([-0.27, 0.08, 0])
    cor = np.array([S.P(p0 + R @ np.array(q)) for q in ((-0.08, -0.0283, 0.25), (0.08, -0.0283, 0.25), (0.08, -0.0283, 0), (-0.08, -0.0283, 0))], np.float32)
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [800, 0], [800, 1250], [0, 1250]]), cor)
    w = cv2.warpPerspective(art, M, (W, H), flags=cv2.INTER_AREA)
    k = cv2.warpPerspective(np.ones(art.shape[:2], np.float32), M, (W, H))[..., None] * (bid == S.bid('cereal'))[..., None]
    im = (im * (1 - k) + 0.86 * w * k).astype(np.uint8)
    cv2.imwrite(TMP + 'printed.png', im[..., ::-1])
    lab = np.zeros(bid.shape, np.uint8)
    for i, n in enumerate(NAMES):
        lab[bid == S.bid(n)] = i + 1
    P = S.P
    np.savez_compressed(TMP + 'printed.npz', lab=lab, z=z.astype(np.float32), names=np.array(NAMES), cam=np.array([P.c, P.r, P.u, P.f]), k=P.k, pos=np.array([S.d.xpos[S.bid(n)] for n in NAMES]))


def ask():
    import numpy as np, torch
    from PIL import Image
    from transformers import Owlv2ForObjectDetection, Owlv2Processor, Sam2Model, Sam2Processor

    torch.manual_seed(0)
    po, mo = Owlv2Processor.from_pretrained(OWL[0], revision=OWL[1]), Owlv2ForObjectDetection.from_pretrained(OWL[0], revision=OWL[1]).eval()
    ps, ms = Sam2Processor.from_pretrained(SAM[0], revision=SAM[1]), Sam2Model.from_pretrained(SAM[0], revision=SAM[1]).eval()
    words = [*ASK, *ABSENT, *TURKISH, *OTHER]

    @torch.no_grad()
    def boxes(im, words):
        """score of every word for every box: (3600 boxes x words), boxes in pixels"""
        i = po(text=[words], images=im, return_tensors='pt')
        t = time.time()
        o = mo(**i)
        t = time.time() - t
        s = torch.sigmoid(o.logits[0]).numpy()
        c = o.pred_boxes[0].numpy() * max(im.size)
        return s, np.stack([c[:, 0] - c[:, 2] / 2, c[:, 1] - c[:, 3] / 2, c[:, 0] + c[:, 2] / 2, c[:, 1] + c[:, 3] / 2], 1), t

    @torch.no_grad()
    def mask(im, box):
        i = ps(images=im, input_boxes=[[[float(v) for v in box]]], return_tensors='pt')
        t = time.time()
        o = ms(**i, multimask_output=False)
        t = time.time() - t
        return ps.post_process_masks(o.pred_masks, i['original_sizes'])[0][0, 0].numpy().astype(bool), t

    iou = lambda a, b: (lambda w, h: w * h / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - w * h))(max(0, min(a[2], b[2]) - max(a[0], b[0])), max(0, min(a[3], b[3]) - max(a[1], b[1])))

    def clean(s, b, least=0.01):
        """non-maximum suppression for one word (C3.5): list of (score, box), best first"""
        out = []
        for i in np.argsort(-s):
            if s[i] < least:
                break
            if all(iou(b[i], q[1]) < 0.5 for q in out):
                out.append((float(s[i]), [round(float(v), 1) for v in b[i]]))
        return out

    J = dict(models=[OWL, SAM], words=words, ask=ASK, turkish=TURKISH, absent=ABSENT, size=[W, H])
    keep = {}
    tim = []
    for name in ['table'] + [f'random{k:02d}' for k in range(N)] + (['printed'] if os.path.exists(TMP + 'printed.png') else []):
        im = Image.open(f'{TMP}{name}.png').convert('RGB')
        q = np.load(f'{TMP}{name}.npz') if os.path.exists(f'{TMP}{name}.npz') else None
        s, b, t = boxes(im, words)
        tim.append(t)
        J[name] = dict(answers={w: clean(s[:, k], b) for k, w in enumerate(words)})
        if q is not None:
            lab, names = q['lab'], [str(x) for x in q['names']]
            true = {}
            for i, n in enumerate(names):
                v, u = np.nonzero(lab == i + 1)
                true[n] = dict(pixels=int(len(u)), box=[int(u.min()), int(v.min()), int(u.max()) + 1, int(v.max()) + 1] if len(u) else None)
            J[name]['true'] = true
        want = ['a cup', 'a red cup', 'a white cup', 'an orange', 'a banana', 'a can', 'a cereal box', 'a box'] if name in ('table', 'printed') else ['a red cup']
        for w in want:
            a = J[name]['answers'][w]
            if a:
                m, tm = mask(im, a[0][1])
                keep[f'{name}|{w}'] = np.packbits(m)
                if q is not None:
                    J[name].setdefault('mask_iou', {})[w] = {n: round(float((m & (lab == i + 1)).sum() / (m | (lab == i + 1)).sum()), 3) for i, n in enumerate(names) if (m & (lab == i + 1)).any()}
                J.setdefault('mask_seconds', []).append(round(tm, 3))
                for j, (sc, bx) in enumerate(a[1:], 1):
                    if name in ('table', 'printed') and sc > 0.2:
                        keep[f'{name}|{w}|{j}'] = np.packbits(mask(im, bx)[0])
        print(name, {w: (round(a[0][0], 2) if (a := J[name]['answers'][w]) else 0) for w in list(ASK)[:7]}, flush=True)
    J['box_seconds'] = [round(t, 3) for t in tim]
    json.dump(J, open(OUT + '.json', 'w'))
    np.savez_compressed(OUT + '.npz', **keep)


{'render': render, 'ask': ask}[sys.argv[1]]() if len(sys.argv) > 1 else print(__doc__)
