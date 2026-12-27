"""Figures of the book chapter D4_2: frames of the animations, still pictures, and the charts drawn again for paper.

    .venv/bin/python D4/D4_part2_book_figures.py      -> ../book/fig/D4_2/

Needs the finished animations and pictures of D4, part 2, and the measured values in the JSON files of this folder.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D4_2') + '/'
read = lambda f: json.load(open(f'{HERE}/{f}.json'))


def frame(f, k=0):
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    return im.convert('RGB')


# (file, frame of an animation, name in the book)
for f, k, name in [
    ('animations/D4_part2_topic3_trip.gif', 60, 'topic3_trip'),
    ('animations/D4_part2_topic3_wifi.gif', 0, 'topic3_wifi'),
    ('animations/D4_part2_slide17_topic5_pipe.gif', 0, 'topic5_pipe'),
    ('animations/D4_part2_slide18_topic5_queue.gif', 0, 'topic5_queue'),
    ('pictures/D4_part2_topic5_spread.png', 0, 'topic5_spread'),
    ('animations/D4_part2_topic6_ab.gif', 0, 'topic6_ab'),
    ('animations/D4_part2_topic6_waves.gif', 0, 'topic6_waves'),
    ('animations/D4_part2_topic6_ring.gif', 0, 'topic6_ring'),
    ('pictures/D4_part2_topic6_views.jpg', 0, 'topic6_views'),
    ('pictures/D4_part2_topic6_signals.png', 0, 'topic6_signals'),
    ('animations/D4_part2_slide31_topic7_xnor.gif', 0, 'topic7_xnor'),
    ('animations/D4_part2_slide39_topic7_lif.gif', 0, 'topic7_lif'),
    ('animations/D4_part2_slide34_topic7_ste.gif', 0, 'G21_ste'),
    ('animations/D4_part2_slide38_topic7_ca.gif', 0, 'G24_ca'),
]:
    im = frame(f, k)
    if name in ('topic6_views',):
        im.save(FIG + name + '.jpg', quality=88)
    else:
        im.save(FIG + name + '.png', optimize=True)
    print(name, im.size)


def strip(ims, h, gap, name, ext='png'):
    ims = [q.resize((round(q.width * h / q.height), h), Image.LANCZOS) for q in ims]
    row = Image.new('RGB', (sum(q.width for q in ims) + gap * (len(ims) - 1), h), 'white')
    x = 0
    for q in ims:
        row.paste(q, (x, 0))
        x += q.width + gap
    row.save(FIG + name + '.' + ext, **(dict(quality=88) if ext == 'jpg' else dict(optimize=True)))
    print(name, row.size)


P = 'pictures/D4_part2_'
strip([frame(P + f) for f in ('slide10_topic3_st1.jpg', 'slide13_topic5_st2.jpg', 'slide13_topic5_st3.jpg', 'slide03_opening_st4.jpg')], 420, 14, 'topic5_stages', 'jpg')
strip([frame(P + f) for f in ('slide10_topic3_st1.jpg', 'slide10_topic3_pr2.jpg', 'slide10_topic3_pr3.jpg')], 420, 14, 'topic3_send', 'jpg')
# the exercise: two moments of the recording
g = [frame('animations/D4_part2_exercise_run.gif', k) for k in (0, 34)]
strip([q.crop((0, 0, 1000, 488)) for q in g], 488, 16, 'exercise', 'jpg')

# the control panel of the exercise, from D4_shared_panel_pictures.py
for k in ('first', 'run'):
    im = frame(f'pictures/D4_part2_exercise_panel_{k}.png')
    im = im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS).quantize(200, dither=Image.Dither.NONE)
    im.save(f'{FIG}exercise_panel_{k}.png', optimize=True)
    print('exercise_panel_' + k, im.size)

# ---------------------------------------------------------------- charts
PL, CL, WA, WX, WI = read('D4_part2_pipeline_on_laptop'), read('D4_part2_way_to_the_cloud'), read('D4_part2_watching'), read('D4_part2_webots_variants'), read('D4_part2_width')
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, Y, G, K, INK, L = '#0B8A8F', '#5B4FB5', '#E4572E', '#D98E1F', '#667480', '#2E9E5B', '#16202A', '#9FB1BE'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.1,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


def label(ax, xs, vs, fmt='{:.0f}', d=1.0, **o):
    for x_, v in zip(xs, vs):
        ax.text(x_, v + d, fmt.format(v), ha='center', va='bottom', weight='medium', color=INK, **o)


def bare(ax):
    ax.spines['left'].set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis='x', length=0)


# round trips
fig, ax = plt.subplots(figsize=(3.9, 1.5))
W = ['Wi-Fi router', 'Frankfurt', 'Virginia (USA)']
for i, (n, q, c) in enumerate((('light alone', [0, 25.7, 91.2], Y), ('median', [CL[w]['median'] for w in W], S), ('99 of 100 are faster', [CL[w]['p99'] for w in W], A))):
    xs = [k + (i - 1) * 0.27 for k in range(3)]
    ax.bar(xs, q, 0.25, color=c, label=n)
    label(ax, xs, q, d=4)
ax.set_xticks(range(3), ['router', 'Frankfurt', 'Virginia, USA'])
ax.set_ylim(0, 255)
ax.legend(loc='upper left', handlelength=1, borderpad=0, labelspacing=0.3)
bare(ax)
save(fig, 'topic3_round_trips')

# four versions
fig, ax = plt.subplots(figsize=(4.7, 1.45))
V = [PL['versions'][k]['stages'] for k in ('1 start', '2 smaller network', '3 boxes all at once', '4 shrink first')]
left = [0] * 4
for j, (n, c) in enumerate((('open', L), ('prepare', Y), ('network', A), ('clean up', T), ('use', G))):
    q = [v[j] for v in V]
    ax.barh(range(4), q, 0.62, left=left, color=c, label=n)
    left = [a + b for a, b in zip(left, q)]
for i, v in enumerate(left):
    ax.text(v + 1.5, i, f'{v:.0f} ms', va='center', weight='medium')
ax.set_yticks(range(4), ['1  first version', '2  smaller network', '3  all boxes in one step', '4  quicker shrinking'])
ax.tick_params(axis='y', length=0, labelcolor=INK)
ax.invert_yaxis()
ax.set_xlim(0, 125)
ax.set_xticks([])
ax.spines['bottom'].set_visible(False)
ax.legend(loc='lower right', handlelength=1, borderpad=0, labelspacing=0.25)
save(fig, 'topic5_versions')

# picture size: time and things found; by distance
Z = WA['size']
k = list(Z)
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.5), gridspec_kw=dict(wspace=0.12))
q = [Z[i]['ms'] for i in k]
a.bar(range(6), q, 0.62, color=A)
label(a, range(6), q, d=0.8)
a.set_title('milliseconds', fontsize=7.4, color=G)
a.set_ylim(0, max(q) * 1.15)
q = [100 * Z[i]['found'] / Z[i]['things'] for i in k]
b.bar(range(6), q, 0.62, color=S)
label(b, range(6), q, '{:.0f}%', d=1)
b.set_title('things found', fontsize=7.4, color=G)
b.set_ylim(0, 78)
for x_ in (a, b):
    x_.set_xticks(range(6), k)
    bare(x_)
save(fig, 'topic5_size')
fig, ax = plt.subplots(figsize=(3.5, 1.6))
for d, n, c in (('chair', 'chairs', A), ('dining table', 'tables', T), ('potted plant', 'plant', K)):
    v = [[u for m, u in Z[i]['by_kind'].items() if m.startswith(d)] for i in k]
    q = [100 * sum(u[0] for u in w) / sum(u[1] for u in w) for w in v]
    ax.plot(range(6), q, 'o-', ms=3, color=c, label=n)
ax.set_xticks(range(6), k)
ax.set_xlabel('width and height of the picture in pixels')
ax.set_ylabel('found, in %')
ax.set_ylim(0, 100)
ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncols=3, handlelength=1.4, borderpad=0, columnspacing=1.2)
save(fig, 'G15_kinds')

# blur
fig, ax = plt.subplots(figsize=(3.7, 1.65))
B = WA['blur']
x = [m[0] for m in B]
for n, key, c, m_ in (('things found', 'found', A, 'o'), ('mean score', 'score', T, 's'), ('sharpness', 'sharp', K, '^')):
    q = [100 * m[1][key] / B[0][1][key] for m in B]
    ax.plot(x, q, m_ + '-', ms=3, color=c, label=n)
ax.set_xlabel('blur in pixels')
ax.set_ylabel('sharp picture = 100')
ax.set_xlim(-0.2, 10.2)
ax.set_ylim(0, 112)
ax.text(8.15, 81, 'mean score', color=T, weight='medium')
ax.text(6.75, 58, 'things found', color=A, weight='medium')
ax.text(1.35, 8, 'sharpness', color=K, weight='medium')
save(fig, 'topic6_blur')

# walls passed by speed
fig, ax = plt.subplots(figsize=(3.3, 1.4))
sp = ['0.5', '1.0', '1.5', '2.0']
for n, key, c, m_ in (('A  newest', '2 newest', G, 'o'), ('B  one bit', '3 binary', T, 's'), ('C  text log', '4 text', A, '^'), ('D  small', '5 small', K, 'D')):
    q = []
    for v in sp:  # five starting places for each speed, two at 0.5 m/s
        w = [WX[(key if v == '1.0' else f'{key} speed {v}') + (f' back {b}' if b else '')]['ok'] for b in ((0, 16) if v == '0.5' else (0, 8, 16, 24, 32))]
        q.append(sum(w) / len(w))
    ax.plot([float(v) for v in sp], q, m_ + '-', ms=3, color=c, label=n)
ax.set_xlabel('speed in m/s')
ax.set_ylabel('walls passed')
ax.set_ylim(0, 10.6)
ax.set_yticks([0, 5, 10])
ax.legend(loc='lower left', handlelength=1.4, borderpad=0, labelspacing=0.3)
save(fig, 'exercise_speed')

# width against bits
fig, ax = plt.subplots(figsize=(3.5, 1.6))
for n, c, m_ in (('32 bits', G, 's'), ('8 bits', A, 'o'), ('1 bit', T, '^')):
    q = [WI[i][n]['mean'] for i in WI]
    ax.plot(range(6), q, m_ + ('--' if n == '8 bits' else '-'), ms=3, color=c, label=n)
ax.set_xticks(range(6), list(WI))
ax.set_ylim(80, 100)
ax.set_xlabel('neurons in each hidden layer')
ax.set_ylabel('correct digits, in %')
ax.legend(loc='lower right', handlelength=1.6, borderpad=0, labelspacing=0.3)
save(fig, 'G22_width')
