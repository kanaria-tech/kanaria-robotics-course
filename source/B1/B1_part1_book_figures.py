"""Figures of the book chapter B1_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python B1/B1_part1_book_figures.py [frames] [charts]      -> ../book/fig/B1_1/

Needs the finished animations and pictures of B1, part 1, and B1_part1_chart_data.json (made by B1_part1_chart_data.py).
The figures s06_s07, s09_four, s16_a, s17_a, s24_a_c and s33_a of the chapter are older and are not made here.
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
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'B1_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# ---------------------------------------------------------------- pictures: (file, frame of an animation, name in the book)
FRAMES = [
    ('animations/B1_part1_slide03_opening_wheel.gif', 0, 'topic1_wheel'),
    ('animations/B1_part1_topic1_speed_limit.gif', 0, 'topic1_speed_limit'),
    ('animations/B1_part1_slide08_topic1_omni.gif', 0, 'topic1_omni'),
    ('animations/B1_part1_topic2_two_positions.gif', 0, 'topic2_two_positions'),
    ('animations/B1_part1_topic7_old_position.gif', 0, 'topic7_old_position'),
    ('animations/B1_part1_slide23_topic7_pctl.gif', 0, 'topic7_first_attempt'),
    ('animations/B1_part1_slide26_topic7_look.gif', 132, 's26_a'),  # its last frame
    ('animations/B1_part1_slide29_topic7_stan.gif', 0, 'topic7_stanley'),
    ('animations/B1_part1_slide30_topic7_mppi.gif', 0, 'topic7_mppi'),
    ('pictures/B1_part1_topic1_car_radius.png', 0, 'topic1_car_radius'),
    ('pictures/B1_part1_topic1_mecanum_wheel.png', 0, 'topic1_mecanum_wheel'),
    ('pictures/B1_part1_topic2_step.png', 0, 'topic2_step'),
    ('pictures/B1_part1_slide15_topic2_euler.png', 0, 'topic2_polygon'),
    ('pictures/B1_part1_topic2_small_turn.png', 0, 'topic2_small_turn'),
    ('pictures/B1_part1_topic7_arc.png', 0, 'topic7_arc'),
    ('pictures/B1_part1_topic7_average.png', 0, 'topic7_average'),
    ('pictures/B1_part1_exercise_tracks.png', 0, 'exercise_tracks'),
    ('pictures/B1_part1_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('pictures/B1_part1_exercise_panel_experiments.png', 0, 'exercise_panel_experiments'),
    ('pictures/B1_part1_G1_wheel_coordinates.png', 0, 'G1_wheel_coordinates'),
    ('pictures/B1_part1_G2_four_moves.png', 0, 'G2_four_moves'),
    ('pictures/B1_part1_G4_ellipses.png', 0, 'G4_ellipses'),
    ('pictures/B1_part1_G5_clusters.png', 0, 'G5_clusters'),
    ('pictures/B1_part1_G6_skid_steer.png', 0, 'G6_skid_steer'),
    ('pictures/B1_part1_G10_weights.png', 0, 'G10_weights'),
]
if do('frames'):
    for src, frame, out in FRAMES:
        im = Image.open(os.path.join(ROOT, src))
        if frame:
            im.seek(frame)
        if im.mode in ('RGBA', 'P'):
            im = im.convert('RGBA')
            white = Image.new('RGBA', im.size, 'white')
            white.alpha_composite(im)
            im = white
        im.convert('RGB').quantize(160, dither=Image.Dither.NONE).save(FIG + out + '.png', optimize=True)
        print(out, im.size)

# ---------------------------------------------------------------- charts
if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B5BF')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })
    J = json.load(open(os.path.join(ROOT, 'B1', 'B1_part1_chart_data.json')))
    W1, W2 = 4.25, 2.7  # inches: one chart alone, two side by side

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0, low=-0.24):
        f, ax = plt.subplots(figsize=size)
        for lab, x, y, col, *st in series:
            q = [(a, b) for a, b in zip(x, y) if b is not None]
            ax.plot(*zip(*q), color=C[col], label=lab, ls=st[0] if st else '-')
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        ax.set_xticks(xt)
        ax.set_yticks(yt)
        if leg:
            ax.legend(loc='upper center', bbox_to_anchor=(0.5, low), ncol=leg, handlelength=1.6, columnspacing=1.4)
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    d = J['fix']
    chart('chart_improve', (W1, 2.0), 'Error of the position in metres', 'Distance driven (m)',
          [('wheels alone', d['s'], d['w'], 'a'), ('wheels and gyroscope', d['s'], d['g'], 't'), ('and a landmark every 10 m', d['s'], d['l'], 'k')],
          (0, 60), (0, 5), range(0, 61, 10), range(6), 3)
    d = J['slip']
    chart('chart_slip', (W1, 1.8), 'Angle turned, in degrees', 'Time (s)',
          [('calculated from the tracks', d['t'], d['wheels'], 'a'), ('measured by the gyroscope', d['t'], d['gyro'], 't')], (0, 3), (0, 100), [0, .5, 1, 1.5, 2, 2.5, 3], range(0, 101, 20), 2, -0.26)
    d = J['look']
    for name, x, keys, xl, lim, ticks in (('chart_valley_metres', 'L', ('v4', 'v6', 'v8'), 'Lookahead (m)', (0.1, 0.8), [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]),
                                          ('chart_valley_seconds', 'T', ('v4t', 'v6t', 'v8t'), 'Lookahead divided by speed (s)', (0.1, 1.7), [0.1, 0.5, 0.9, 1.3, 1.7])):
        chart(name, (W2, 1.8), 'Average distance to the path (cm)', xl, [(f'{v} m/s', d[x], d[k], c) for v, k, c in zip((0.4, 0.6, 0.8), keys, 'sta')], lim, (0, 12), ticks, range(0, 13, 4), 3, -0.28)
    d = J['prof']
    chart('chart_speed', (W1, 2.0), 'Speed in m/s along the path of the exercise', 'Way along the path (m)',
          [('highest speed that the bend allows', d['s'], d['lim'], 'l'), ('plan with braking and accelerating', d['s'], d['v'], 'a')], (0, 9.5), (0, 1.1), range(0, 10), [0, .2, .4, .6, .8, 1], 2)
    d = J['blame']
    chart('chart_blame', (W1, 1.8), 'Distance from the line in centimetres, lookahead 10 cm', 'Time (s)',
          [('experiment 2: position 0.15 s old', d['t'], d['2'], 'a'), ('experiment 7: no delay', d['t'], d['7'], 'k')], (0, 24), (-30, 30), range(0, 25, 4), range(-30, 31, 10), 2, -0.26)
    d = J['tyre']
    chart('G6_grip', (W1, 1.8), 'Force divided by load', 'Slip in percent', [('dry', d['s'], d['dry'], 's'), ('wet', d['s'], d['wet'], 't'), ('ice', d['s'], d['ice'], 'g')], (0, 100), (0, 1.1), range(0, 101, 20), [0, .2, .4, .6, .8, 1], 3, -0.26)
    d = J['stab']
    end = next(i for i, v in enumerate(d['1.7']) if abs(v) > 10)
    chart('G7_delay', (W1, 2.0), 'Distance from the line in centimetres', 'Time (s)',
          [('1.7', d['t'][: end + 1], d['1.7'][: end + 1], 'a'), ('2.0', d['t'], d['2.0'], 'p'), ('3.0', d['t'], d['3.0'], 's'), ('5.0', d['t'], d['5.0'], 't')], (0, 5), (-10, 10), range(6), range(-10, 11, 5), 4)
    d = J['stan']
    chart('G8_return', (W1, 1.8), 'Distance of the front wheel from the path in metres', 'Time (s)', [(f'{v} m/s', d['t'], d[str(v)], c) for v, c in ((3, 's'), (6, 't'), (20, 'a'))], (0, 4), (0, 3), range(5), range(4), 3, -0.26)
