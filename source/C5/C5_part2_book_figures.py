"""Figures of the book chapter C5_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python C5/C5_part2_book_figures.py [frames] [pairs] [charts]      -> ../book/fig/C5_2/

Needs the finished animations and pictures of C5, part 2, and C5_part2_numbers_all.json (made by C5_part2_numbers_all.py).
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
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C5_2') + '/'
os.makedirs(FIG, exist_ok=True)
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
A, P = 'animations/C5_part2_', 'pictures/C5_part2_'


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


def crop(im, box):
    return im.crop((box[0], box[1], box[2] or im.width, box[3] or im.height))


def save(im, name, colours=200):
    im.quantize(colours, dither=Image.Dither.NONE).save(FIG + name + '.png', optimize=True)
    print(name, im.size)


# ---------------------------------------------------------------- name in the book: file, moment (0 to 1), cut (left, top, right, bottom)
# parts that the caption says already are cut away
FRAMES = {
    'topic4_corners': (P + 'topic4_corners.png', 0, None),
    'topic4_two_metres': (A + 'topic4_two_metres.gif', 1, None),
    'topic4_pieces': (P + 'topic4_pieces.png', 0, None),
    'topic4_boxes': (P + 'topic4_boxes.png', 0, None),
    'topic4_carpark': (A + 'topic4_carpark.gif', 1, (0, 96, None, None)),
    'topic4_guesses': (P + 'topic4_guesses.png', 0, None),
    'topic4_prices': (P + 'topic4_prices.png', 0, None),
    'topic4_between': (A + 'topic4_between.gif', 1, (0, 96, None, None)),
    'topic5_improve': (A + 'topic5_improve.gif', 1, (0, 96, None, None)),
    'topic5_wishes': (P + 'topic5_wishes.png', 0, None),
    'topic5_distance': (P + 'topic5_distance.png', 0, None),
    'topic5_stuck': (P + 'topic5_stuck.png', 0, (0, 96, None, None)),
    'topic5_tries': (A + 'topic5_tries.gif', 1, (0, 96, None, None)),
    'topic5_ways': (P + 'topic5_ways.png', 0, None),
    'topic6_cleaners': (A + 'topic6_cleaners.gif', 1, None),
    'topic6_direction': (P + 'topic6_direction.png', 0, None),
    'topic6_pieces': (A + 'topic6_pieces.gif', 1, (0, 96, None, None)),
    'topic6_overlap': (P + 'topic6_overlap.png', 0, None),
    'topic6_field_steps': (A + 'topic6_field_steps.gif', 1, (0, 96, None, None)),
    'topic7_two_answers': (P + 'topic7_two_answers.png', 0, None),
    'topic7_by_hand': (P + 'topic7_by_hand.png', 0, None),
    'topic7_shortcuts': (A + 'topic7_shortcuts.gif', 1, (0, 96, None, None)),
    'topic7_campus': (P + 'topic7_campus.png', 0, None),
    'topic8_training': (P + 'topic8_training.png', 0, None),
    'topic8_arrows': (A + 'topic8_arrows.gif', 1, (0, 96, None, None)),
    'topic8_wet': (P + 'topic8_wet.png', 0, None),
    'topic8_guess': (P + 'topic8_guess.png', 0, None),
    'topic8_walker': (A + 'topic8_walker.gif', 1, None),
    'exercise': (A + 'simulation_lanes.gif', 1, None),
    'exercise_panel_first': (P + 'exercise_panel_first.png', 0, None),
    'exercise_panel_run': (P + 'exercise_panel_run.png', 0, None),
    'G10_words': (P + 'G10_words.png', 0, None),
    'G12_swept': (P + 'G12_swept.png', 0, None),
    'G12_steps': (P + 'G12_steps.png', 0, None),
    'G15_width': (P + 'G15_width.png', 0, None),
}
if do('frames'):
    for name, (src, part, box) in FRAMES.items():
        im = frame(src, part)
        save(crop(im, box) if box else im, name)

if do('pairs'):  # the same round trip at the start and at the end
    a, b = crop(frame(P + 'topic6_round_trip_start.png'), (0, 96, None, None)), crop(frame(A + 'topic6_round_trip.gif', 1), (0, 96, None, None))
    b = b.resize(a.size, Image.LANCZOS)
    out = Image.new('RGB', (a.width * 2 + 60, a.height), 'white')
    out.paste(a, (0, 0))
    out.paste(b, (a.width + 60, 0))
    save(out, 'topic6_round_trip')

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
    J = json.load(open(os.path.join(ROOT, 'C5', 'C5_part2_numbers_all.json')))

    def done(f, name):
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    def grid_y(ax):
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)

    t = J['tries']
    n = [1, 2, 4, 8, 16, 24, 50, 100, 200]
    v = [100 * t[f'solved with {k}'][0] for k in n]
    f, ax = plt.subplots(figsize=(4.0, 1.7))
    ax.bar(range(9), v, color=C['t'], width=0.78)
    for i, b in enumerate(v):
        ax.text(i, b + 2, f'{b:.0f}' if b < 99.2 or b > 99.9 else f'{b:.1f}', ha='center', color=C['i'], fontsize=7.4)
    ax.set_xticks(range(9), [str(k) for k in n])
    ax.set(yticks=[], ylim=(0, 108), xlabel='Number of tries')
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='x', length=0)
    ax.set_title('Rooms with a free way, of 100')
    done(f, 'chart_tries')

    s = J['smooth']
    pr = list(zip(s['curve']['s'], s['curve']['lim'], s['curve']['v']))
    if pr:
        x, lim, sp = zip(*pr)
        f, (ax, bx) = plt.subplots(1, 2, figsize=(5.4, 1.7), width_ratios=(1.7, 1))
        ax.plot(x, lim, color=C['g'], label='highest speed in the bends')
        ax.plot(x, sp, color=C['a'], label='speed of the robot')
        ax.set(xlim=(0, max(x)), ylim=(0, 1.1), xlabel='Way (m)', yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
        grid_y(ax)
        ax.set_title('Speed along the way (m/s)')
        ax.legend(loc='lower center', bbox_to_anchor=(0.5, 0.02), handlelength=1.4)
        b = s['bend']
        bx.plot(b['s'], b['lim'], color=C['g'])
        bx.plot(b['s'], b['v'], color=C['a'])
        bx.set(xlim=(6, 8), ylim=(0.6, 1.05), xlabel='Way (m)', yticks=[0.6, 0.7, 0.8, 0.9, 1.0], xticks=[6, 6.5, 7, 7.5, 8])
        grid_y(bx)
        bx.set_title('The first bend')
        f.tight_layout()
        done(f, 'chart_speed')

    q = [c for c in J['chance']['curve'] if c[0] <= 1200]
    x = [0] + [c[0] for c in q]
    f, ax = plt.subplots(figsize=(4.25, 1.9))
    ax.fill_between(x, [0] + [c[1] for c in q], [0] + [c[3] for c in q], color=C['l'], alpha=0.55, lw=0, label='middle 80% of 200 runs')
    ax.plot(x, [0] + [c[2] for c in q], color=C['t'], label='typical run (median)')
    ax.plot(x, [0] + [c[4] for c in q], color=C['g'], lw=1, ls='--', label='the law of C5.G14')
    ax.set(xlim=(0, 1200), ylim=(0, 102), xlabel='Seconds', yticks=[0, 20, 40, 60, 80, 100])
    ax.set_xticks([0, 200, 400, 600, 800, 1000, 1200], ['0', '200', '400', '600', '800', '1,000', '1,200'])
    grid_y(ax)
    ax.set_title('Clean floor (%), cleaning by chance')
    ax.legend(loc='lower right', handlelength=1.6)
    done(f, 'chart_chance')

    h = J['curves']['shift']
    f, ax = plt.subplots(figsize=(4.0, 1.8))
    ax.plot([q[0] for q in h], [q[1] for q in h], color=C['t'])
    ax.plot([q[0] for q in h], [q[2] for q in h], color=C['s'])
    ax.text(0.8, 31, 'only forwards', color=C['t'], fontsize=7.4)
    ax.text(6.4, 6, 'with the reverse gear', color=C['s'], fontsize=7.4)
    ax.set(xlim=(0, 18), ylim=(0, 40), xlabel='Goal so many metres to the left', xticks=[0, 3, 6, 9, 12, 15, 18])
    grid_y(ax)
    ax.set_title('Shortest way (m)')
    done(f, 'G10_shift')
