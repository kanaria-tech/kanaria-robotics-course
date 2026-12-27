"""B2, part 2: the figures of the book chapter in book/fig/B2_2/. They are the pictures of the slides, single frames of the animations, or charts with the data of the charts in the deck.
Run it after a picture has changed. Needs B2_part2_numbers_all.json. The opening picture hero.jpg is not made here.
python3 B2/B2_part2_book_figures.py"""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from PIL import Image

BOOK = os.path.join(os.path.dirname(ROOT), 'book')
OUT = BOOK + '/fig/B2_2/'
P, A = 'pictures/B2_part2_', 'animations/B2_part2_'

# name in the book: (file, frame or None, box to cut out or None)
FIGURES = {
    'topic3_wall.png': (A + 'slide05_topic3_wall.gif', 0, None),
    'topic3_sign.png': (P + 'topic3_sign.png', None, None),
    'topic3_spring.png': (A + 'slide06_topic3_spring.gif', 0, None),
    'topic3_task.png': (P + 'slide10_topic3_task.png', None, None),
    'topic5_lead.png': (A + 'slide15_topic5_lead.gif', 60, None),
    'topic5_square.png': (A + 'slide17_topic5_tele.gif', 0, None),
    'topic5_guide.png': (A + 'slide19_topic5_guide.gif', 0, None),
    'topic5_wish.png': (P + 'topic5_wish.png', None, None),
    'topic7_look.png': (A + 'topic7_look.gif', 0, None),
    'topic7_four.png': (A + 'slide23_topic7_ibvs.gif', 21, None),
    'topic7_patterns.png': (P + 'slide24_topic7_flow.png', None, None),
    'topic7_retreat.png': (P + 'topic7_retreat_far.png', None, None),
    'topic8_box.png': (A + 'slide31_topic8_two.gif', 0, None),
    'topic8_internal.png': (P + 'topic8_internal.png', None, None),
    'topic8_attempts.png': (P + 'topic8_attempts.png', None, None),
    'exercise.png': (A + 'slide38_simulation_ex2.gif', 110, None),
    'exercise_panel_first.png': (P + 'exercise_panel_first.png', None, None),
    'exercise_panel_run.png': (P + 'exercise_panel_run.png', None, None),
    'G12_press.png': (P + 'G12_press.png', None, None),
    'G14_ellipse.png': (P + 'G14_ellipse.png', None, None),
}


def save(im, name):
    if name.endswith('.jpg'):
        im.save(OUT + name, quality=90, dpi=(300, 300))
    else:  # a picture with smooth colours keeps all of them; the drawings need only 256
        few = im.getcolors(4096) is not None
        (im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) if few else im).save(OUT + name, optimize=True, dpi=(300, 300))


def opened(file, frame=None, box=None):
    im = Image.open(file)
    if frame is not None:
        im.seek(frame)
    im = im.convert('RGBA')
    im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im).convert('RGB')
    return im.crop(box) if box else im


for name, (file, frame, box) in FIGURES.items():
    save(opened(file, frame, box), name)

# the four ways to hold in one row
four = [opened(P + f'slide32_topic8_g{k}.png') for k in range(1, 5)]
w, h = four[0].size
row = Image.new('RGB', (4 * w + 3 * 14, h), 'white')
for k, im in enumerate(four):
    row.paste(im, (k * (w + 14), 0))
save(row.resize((1800, round(1800 * row.size[1] / row.size[0])), Image.LANCZOS), 'topic8_four.jpg')

# ---------------------------------------------------------------- charts
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

for f in ('Regular', 'Medium'):
    font_manager.fontManager.addfont(BOOK + f'/fonts/FiraSans-{f}.ttf')
INK, G, GR, S, T, C, K, AM = '#15202B', '#66727F', '#C9D1D9', '#0B8A8F', '#5B4FBF', '#E2552B', '#2E9E5B', '#C98500'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 7.5, 'axes.edgecolor': G, 'axes.linewidth': 0.6, 'xtick.color': G, 'ytick.color': G, 'axes.labelcolor': INK, 'text.color': INK, 'pdf.fonttype': 42, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'xtick.major.size': 2.5, 'ytick.major.size': 0})
N = json.load(open('B2/B2_part2_numbers_all.json'))
made = 0


def axes(title, x, wide=2.9, high=1.95, grid='y'):
    f, a = plt.subplots(figsize=(wide, high))
    a.set_title(title, loc='left', fontsize=8, fontweight='medium', pad=6)
    a.set_xlabel(x, fontsize=7.5)
    a.grid(axis=grid, color=GR, lw=0.5)
    a.set_axisbelow(True)
    for k in ('top', 'right', 'left'):
        a.spines[k].set_visible(False)
    return f, a


def done(f, name):
    global made
    f.savefig(OUT + name, bbox_inches='tight', pad_inches=0.02)
    plt.close(f)
    made += 1


def say(a, x, y, text, colour, **kw):
    a.text(x, y, text, color=colour, fontsize=7.5, fontweight='medium', **kw)


f, a = axes('Distance from the goal (mm)', 'Time (s)')
for d, c, n, at in (('10', C, 'd = 10', (0.66, 30)), ('200', T, 'd = 200', (0.24, 33)), ('70', S, 'd = 70', (0.52, -9))):
    a.plot(N['damp']['t'], N['damp'][d]['x'], c, lw=1.4)
    say(a, *at, n, c)
a.axhline(0, color=G, lw=0.6)
a.set_xlim(0, 2), a.set_ylim(-42, 54)
done(f, 'topic3_damping.pdf')

f, a = axes('Force on the wall (N)', 'Time (s)')
for k, c, n, at in (('pos', C, 'position: 143 N', (1.32, 127)), ('force', S, 'force: 15 N', (1.62, 23)), ('imp', T, 'spring: 5 N', (1.62, -11))):
    a.plot(N['wall']['t'], N['wall'][k]['F'], c, lw=1.4)
    say(a, *at, n, c)
a.set_xlim(0, 2.4), a.set_ylim(-16, 152), a.set_yticks([0, 50, 100, 150])
done(f, 'topic3_forces.pdf')

f, a = axes('Force on the surface (N), wanted: 15', 'Surface higher than in the drawing (mm)')
a.plot([-4, -0.75, 4], [0, 0, 95], C, lw=1.5)
a.plot(N['soft']['e'], N['soft']['soft'], S, lw=1.5)
say(a, -3.9, 60, '20,000 N/m,\n0.75 mm deep', C), say(a, -3.9, 22, '500 N/m, 30 mm deep', S)
a.set_xlim(-4, 4), a.set_ylim(0, 100)
done(f, 'topic3_soft.pdf')

f, a = axes('Force (N), wanted: 15', 'Time (s)', 3.9)
for k, c, n, at in (('50000', C, '50,000 N/m', (0.81, 34)), ('20000', AM, '20,000 N/m', (0.81, 18.5)), ('5000', S, '5,000 N/m', (0.81, 10))):
    a.plot(N['delay']['t'], N['delay'][k]['F'], c, lw=1.4)
    say(a, *at, n, c, va='center')
a.set_xlim(0, 0.8), a.set_ylim(0, 41)
done(f, 'topic3_hammer.pdf')

f, a = axes('Remaining error (per cent)', 'Time (s)')
for k, c, n, at in (('1', AM, '1 per second', 0), ('4', S, '4', 0), ('12', C, '12', 0)):
    a.plot(N['vs']['t'], N['vs'][k]['e'], c, lw=1.4, label=n)
a.legend(frameon=False, fontsize=7.5, ncol=3, loc='upper right', bbox_to_anchor=(1.02, 1.06), handlelength=1.2, columnspacing=1.1)
a.axhline(0, color=G, lw=0.6)
a.set_xlim(0, 2.4), a.set_ylim(-105, 125), a.set_yticks([-100, -50, 0, 50, 100])
done(f, 'topic7_late.pdf')

f, a = axes('Success (per cent)', '', 3.9)
rows = (('GR00T N1.5', 48.5, 19.8), ('ACT', 29.5, 13.0), ('π0.5', 27.3, 19.7), ('Diffusion Policy', 12.9, 3.8))
x = np.arange(4)
for q, c, n, dx in ((1, S, 'known scene', -0.19), (2, C, 'changed scene', 0.19)):
    a.bar(x + dx, [r[q] for r in rows], 0.36, color=c, label=n)
    for i, r in enumerate(rows):
        a.text(i + dx, r[q] + 1, f'{r[q]}', ha='center', fontsize=7, color=INK)
a.set_xticks(x, [r[0] for r in rows]), a.set_ylim(0, 60)
a.legend(frameon=False, fontsize=7.5, loc='upper right', handlelength=1)
done(f, 'topic8_bench.pdf')

f, a = axes('Energy of hand and springs (joule)', 'Time (ms)')
for k, c, n, at in (('0.04', C, '40 ms late', (68, 4.4)), ('0.02', AM, '20 ms late', (128, 1.62)), ('0', S, 'no delay', (128, 0.52))):
    a.plot(1000 * np.array(N['energy']['t'][:41]), N['energy'][k]['E'][:41], c, lw=1.4)
    say(a, *at, n, c)
a.set_xlim(0, 200), a.set_ylim(0, 6)
done(f, 'G15_energy.pdf')

f, a = axes('Largest stiffness of the surface (1,000 N/m)', 'Lag of the arm (ms)')
w_ = np.linspace(21, 78.53, 600)  # frequency at the limit: tan(0.02 w) = 1 / (T w), stiffness = w / sin(0.02 w) / 0.002
lag, k_ = 1000 / (w_ * np.tan(0.02 * w_)), w_ / np.sin(0.02 * w_) / 0.002
m = N['delay']['map']
assert np.abs(np.interp(m['lag_ms'], lag[::-1], k_[::-1]) - np.array(m['k'])).max() < 120
a.plot(lag, k_ / 1000, T, lw=1.5)
say(a, 40, 21.5, 'calm below the line', T)
a.set_xlim(0, 100), a.set_ylim(0, 42)
done(f, 'G16_limit.pdf')

f, a = axes('Largest stiffness of the surface (1,000 N/m)', 'Virtual brake D (Ns/m)')
D_ = np.linspace(20, 600, 100)
a.plot(D_, D_ * (5 + D_ * 0.02) / (5 * 0.02) / 1000, T, lw=1.5)
for d, k in N['adm']['D'].items():
    a.plot(int(d), k / 1000, 'o', color=T, ms=3)
    a.annotate(f'{k / 1000:.0f}', (int(d), k / 1000), (-3, 4), textcoords='offset points', ha='right', fontsize=7)
a.set_xlim(0, 620), a.set_ylim(0, 112)
done(f, 'G17_admittance.pdf')

f, a = axes('Position (mm), wall at 50 mm', 'Time (s)', 3.9)
t = N['bilateral']['t']
for k, w_, c, n, at in (('direct_0.02', 'leader', C, 'leader, direct, 20 ms', (2.55, 52)), ('direct_0.02', 'follower', AM, 'follower, direct, 20 ms', (2.55, 42)), ('wave_0.05', 'leader', S, 'leader, waves, 50 ms', (2.55, 66))):
    a.plot(t[:251], N['bilateral'][k][w_][:251], c, lw=1.2)
    say(a, *at, n, c, va='center')
a.set_xlim(0, 2.5), a.set_ylim(0, 80)
done(f, 'G20_waves.pdf')

f, a = axes('Largest distance of the camera (cm)', 'Turn that is missing (degrees)')
th = np.linspace(0, 168, 200)
a.plot(th, 50 / np.cos(np.radians(th / 2)), G, lw=1, ls=(0, (4, 2)))
q = np.array([[r[0], r[1]] for r in N['ibvs']['retreat'] if r[0] <= 165])
a.plot(q[:, 0], q[:, 1], 'o', color=C, ms=3.5)
say(a, 8, 215, 'line: formula\npoints: simulation', G)
a.set_xlim(0, 180), a.set_ylim(0, 420), a.set_xticks([0, 30, 60, 90, 120, 150, 180])
done(f, 'G21_retreat.pdf')

print(len(FIGURES) + 1, 'pictures and', made, 'charts in', os.path.relpath(OUT, ROOT))
