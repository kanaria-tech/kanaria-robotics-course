"""Figures of the book chapter C5_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python C5/C5_part1_book_figures.py [frames] [pairs] [charts]      -> ../book/fig/C5_1/

Needs the finished animations and pictures of C5, part 1, and C5_part1_numbers_all.json (made by C5_part1_numbers_all.py).
"""
import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C5_1') + '/'
os.makedirs(FIG, exist_ok=True)
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
A, P = 'animations/C5_part1_', 'pictures/C5_part1_'


def frame(src, part=0.0):
    """One frame of an animation (part 0 = first, 1 = last) or a picture, on white."""
    im = Image.open(os.path.join(ROOT, src))
    n = getattr(im, 'n_frames', 1)
    if n > 1:
        im.seek(min(n - 1, int(round(part * (n - 1)))))
    im = im.convert('RGBA')
    white = Image.new('RGBA', im.size, 'white')
    white.alpha_composite(im)
    return white.convert('RGB')


def save(im, name, colours=200):
    im.quantize(colours, dither=Image.Dither.NONE).save(FIG + name + '.png', optimize=True)
    print(name, im.size)


# ---------------------------------------------------------------- single pictures: name in the book, file
FRAMES = {
    'topic1_sofa': A + 'topic1_sofa.gif', 'topic1_angles': P + 'topic1_angles.png', 'topic1_graph': P + 'topic1_graph.png',
    'topic1_cells': P + 'slide08_topic1_cells.png', 'topic1_neighbours': P + 'topic1_neighbours.png', 'topic1_safe': P + 'topic1_cost_safe.png',
    'topic1_quiet': P + 'topic1_cost_quiet.png', 'topic1_wave': P + 'topic1_wave.png', 'topic1_hand': A + 'slide12_topic1_hand.gif',
    'topic1_lists': P + 'topic1_lists.png', 'topic1_two': P + 'topic1_byhand_two.png', 'topic1_compare': P + 'topic1_byhand_compare.png',
    'topic1_astar': A + 'topic1_astar.gif', 'topic1_adm': P + 'slide15_topic1_adm.png', 'topic1_guesses': P + 'topic1_guesses.png',
    'topic1_trap': A + 'topic1_trap.gif', 'topic1_string': A + 'topic1_string.gif', 'topic1_string_robot': P + 'topic1_string_robot.png',
    'topic1_repair': A + 'topic1_repair.gif',
    'topic2_prm': A + 'topic2_prm.gif', 'topic2_step': P + 'topic2_step.png', 'topic2_rrt': A + 'topic2_rrt.gif', 'topic2_empty': A + 'topic2_empty.gif',
    'topic2_many': P + 'topic2_many.png', 'topic2_star_step': P + 'topic2_star_step.png', 'topic2_star': A + 'topic2_star.gif', 'topic2_cut': P + 'topic2_cut.png',
    'topic2_doors': P + 'topic2_doors.png', 'topic2_tests': P + 'topic2_tests.png',
    'topic3_cat': A + 'topic3_cat.gif', 'topic3_movements': P + 'topic3_movements.png', 'topic3_fan': P + 'topic3_fan.png', 'topic3_weights': P + 'topic3_weights.png',
    'topic3_person': A + 'topic3_person.gif', 'topic3_stuck': A + 'topic3_stuck.gif', 'topic3_newplan': A + 'topic3_newplan.gif',
    'exercise': A + 'simulation_labyrinth.gif', 'exercise_corner': P + 'exercise_corner.png',
    'exercise_panel_first': P + 'exercise_panel_first.png', 'exercise_panel_run': P + 'exercise_panel_run.png',
    'G1_ties': P + 'G1_ties.png', 'G2_reopen': P + 'G2_reopen.png', 'G4_any_angle': P + 'G4_any_angle.png', 'G5_lattice': P + 'G5_lattice.png',
    'G7_two_ways': P + 'G7_two_ways.png', 'G8_samplers': P + 'G8_samplers.png', 'G9_window': P + 'G9_window.png', 'G9_time': P + 'G9_time.png',
}
# parts that the caption says already are cut away (left, top, right, bottom)
CROP = {'topic1_hand': (0, 0, 940, None), 'topic3_stuck': (0, 96, None, None), 'topic3_newplan': (0, 96, None, None)}


def crop(im, box):
    return im.crop((box[0], box[1], box[2] or im.width, box[3] or im.height))


if do('frames'):
    for name, src in FRAMES.items():
        im = frame(src, 0.0)
        save(crop(im, CROP[name]) if name in CROP else im, name)

# ---------------------------------------------------------------- several frames of one animation in one picture
def grid(ims, cols, gap):
    w, h = ims[0].size
    rows = -(-len(ims) // cols)
    out = Image.new('RGB', (cols * w + (cols - 1) * gap, rows * h + (rows - 1) * gap), 'white')
    for i, im in enumerate(ims):
        out.paste(im, ((i % cols) * (w + gap), (i // cols) * (h + gap)))
    return out


if do('pairs'):
    g = A + 'slide06_topic1_fat.gif'
    save(grid([crop(frame(g, v), (0, 96, None, None)) for v in (0.35, 0.0)], 2, 40), 'topic1_fat')
    g = A + 'topic1_byhand.gif'
    save(grid([crop(frame(g, v), (0, 96, 850, None)) for v in (0.0, 0.17, 0.42, 0.75)], 2, 60), 'topic1_byhand')  # steps 2, 4, 7 and 11

# ---------------------------------------------------------------- charts
if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#BDB7E6')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })
    J = json.load(open(os.path.join(ROOT, 'C5', 'C5_part1_numbers_all.json')))

    def done(f, name):
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    def hbar(name, size, title, labels, v, col, fmt, hi):
        f, ax = plt.subplots(figsize=size)
        y = list(range(len(v)))[::-1]
        ax.barh(y, v, color=C[col], height=0.66)
        for a, b in zip(y, v):
            ax.text(b + hi * 0.012, a, fmt(b), va='center', color=C['i'], fontsize=7.4, fontweight='medium')
        ax.set_yticks(y, labels)
        ax.tick_params(axis='y', length=0, labelcolor=C['i'])
        ax.set(xlim=(0, hi), xticks=[])
        ax.spines['bottom'].set_visible(False)
        ax.set_title(title)
        done(f, name)

    b = J['bench']
    print('bench', b.keys())
    names = [('Dijkstra, no guess', 'none'), ('Straight line', 'line'), ('Octile', 'octile'), ('Manhattan (too high)', 'manhattan'), ('Octile × 1.5', 'x1.5'), ('Octile × 2', 'x2'), ('Octile × 5', 'x5'), ('Only the guess', 'greedy')]
    extra = [b[k]['extra'] for _, k in names]
    hbar('chart_work', (2.05, 2.0), 'Finished cells, % of Dijkstra', [n for n, _ in names], [b[k]['work'] for _, k in names], 's', lambda v: f'{v:.0f}' if v > 99 else f'{v:.1f}', 118)
    hbar('chart_extra', (2.05, 2.0), 'Way longer on average, %', [n for n, _ in names], extra, 'a', lambda v: f'{v:.1f}' if v else '0', 12)

    h = J['rrt']['histogram']
    h = h[:7] + [sum(h[7:])]
    f, ax = plt.subplots(figsize=(4.25, 1.75))
    ax.bar(range(8), h, color=C['t'], width=0.8)
    for i, v in enumerate(h):
        ax.text(i, v + 8, str(v), ha='center', color=C['i'], fontsize=7.4)
    ax.set_xticks(range(8), ['0–100', '100–200', '200–300', '300–400', '400–500', '500–600', '600–700', '> 700'], fontsize=6.3)
    ax.set(yticks=[], xlabel='Attempts until the first way', ylim=(0, 450))
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='x', length=0)
    ax.set_title('Number of trees, out of 1,000 with the same question')
    done(f, 'chart_attempts')

    s = J['star']
    k = s['x'].index(next(v for v in s['x'] if v >= 700))
    f, ax = plt.subplots(figsize=(4.25, 1.9))
    ax.fill_between(s['x'][k:], s['low'][k:], s['high'][k:], color=C['l'], alpha=0.55, lw=0, label='middle 80% of 200 runs')
    ax.plot(s['x'][k:], s['mid'][k:], color=C['t'], label='median')
    ax.axhline(12.04, color=C['k'], lw=1.2, label='shortest possible')
    ax.set(xlim=(500, 4000), ylim=(12, 16), xlabel='Attempts', yticks=[12, 13, 14, 15, 16])
    ax.set_xticks([500, 1000, 1500, 2000, 2500, 3000, 3500, 4000], ['500', '1,000', '1,500', '2,000', '2,500', '3,000', '3,500', '4,000'])
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_axisbelow(True)
    ax.set_title('Length of the way of RRT* in metres')
    ax.legend(loc='upper right')
    done(f, 'chart_star')

    d = J['cdf']
    f, ax = plt.subplots(figsize=(4.25, 1.7))
    ax.plot(d['attempts'], d['without_way'], color=C['t'])
    ax.set(xlim=(0, 1100), ylim=(0, 100), xlabel='Attempts', yticks=[0, 20, 40, 60, 80, 100])
    ax.set_xticks([0, 200, 400, 600, 800, 1000], ['0', '200', '400', '600', '800', '1,000'])
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_title('Trees that are still without a way, in percent of 1,000')
    done(f, 'G6_failure')

    hbar('G7_radius', (3.6, 1.6), 'Extra length after 20,000 attempts, in percent', ['γ = 1.1', 'γ = 2.1', 'γ = 4.2', 'γ = 7.5 (limit)', 'γ = 10.6', 'fixed circle, 45 cm'],
         [25.2, 22.76, 3.08, 0.53, 0.29, 0.19], 'a', lambda v: f'{v:.1f}', 28)

    f, ax = plt.subplots(figsize=(3.6, 1.6))
    n = [2, 3, 4, 5, 6, 7, 8, 10]
    ax.plot(n, [J['dims'][str(i)]['half_open'][1] for i in n], color=C['s'], marker='o', ms=3)
    ax.set(xlim=(1.7, 10.3), ylim=(0, 40), xlabel='Number of dimensions', xticks=range(2, 11), yticks=[0, 10, 20, 30, 40])
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_title('Attempts until a way is found, median of 200 runs')
    done(f, 'G8_dimensions')
