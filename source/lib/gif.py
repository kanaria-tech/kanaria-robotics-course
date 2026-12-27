import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import subprocess, numpy as np, os, tempfile, cv2


def write_gif(frames, fn, fps=20, colors=200, dither='sierra2_4a', hold_last=0, hold_first=0):
    """Looping GIF for PowerPoint. The hold of the end state comes FIRST: same loop, but frame 1 (used in print) shows the result.
    The background colour (top-left pixel) is forced into the palette so it stays exact."""
    fr = [frames[-1]] * hold_last + [frames[0]] * hold_first + list(frames)
    h, w = fr[0].shape[:2]
    raw = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-']
    data = [np.ascontiguousarray(f, dtype=np.uint8).tobytes() for f in fr]

    def feed(cmd):
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for d in data:
            p.stdin.write(d)
        p.stdin.close()
        p.wait()

    pal = tempfile.mktemp('.png')
    feed(raw + ['-vf', f'palettegen=max_colors={colors}:stats_mode=full:reserve_transparent=0', pal])
    P = cv2.imread(pal, cv2.IMREAD_UNCHANGED)
    # exact common flat colours
    sample = np.concatenate([f[::7, ::7].reshape(-1, 3) for f in fr[:: max(1, len(fr) // 12)]])
    u, c = np.unique(sample, axis=0, return_counts=True)
    top = u[np.argsort(-c)[:6]]
    used = set()
    for t in top:
        bgr = t[::-1].astype(int)
        d = ((P[..., :3].astype(int) - bgr) ** 2).sum(-1).astype(float)
        for q in used:
            d[q] = 1e9
        k = np.unravel_index(d.argmin(), d.shape)
        if d[k] < 200:
            P[k][:3] = bgr
            used.add(k)
    cv2.imwrite(pal, P)
    feed(raw + ['-i', pal, '-lavfi', f'paletteuse=dither={dither}:diff_mode=rectangle', '-loop', '0', fn])
    os.remove(pal)
    c = cv2.VideoCapture(fn)
    ok, f0 = c.read()
    print(os.path.basename(fn), f'{w}x{h}', len(fr), 'fr', round(os.path.getsize(fn) / 1e6, 2), 'MB bg', fr[0][0, 0].tolist(), f0[0, 0][::-1].tolist())
