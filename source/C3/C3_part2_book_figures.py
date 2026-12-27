"""Figures of the book chapter C3_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python C3/C3_part2_book_figures.py [frames] [charts]      -> ../book/fig/C3_2/

Needs the finished animations and pictures of C3, part 2, and C3_part2_numbers.json. hero.jpg is older and is not made here."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C3_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

P, G = 'pictures/C3_part2_', 'animations/C3_part2_'
# (file, name in the book). The first frame of every animation is its best still picture
FRAMES = [
    (P + 'opening_doors.png', 'opening_doors.png'),
    (P + 'opening_steps.png', 'opening_steps.png'),
    (P + 'topic2_tail.png', 'topic2_tail.png'),
    (G + 'slide07_topic2_walk.gif', 'topic2_walk.png'),
    (P + 'slide08_topic2_100.png', 'topic2_count.png'),
    (P + 'topic2_corridor_steps.png', 'topic2_corridor.png'),
    (P + 'topic3_four_looks.png', 'topic3_four_looks.png'),
    (G + 'slide15_topic3_kf1.gif', 'topic3_round.png'),
    (P + 'slide20_topic3_cov.png', 'topic3_together.png'),
    (P + 'topic3_direction.png', 'topic3_direction.png'),
    (P + 'topic3_banana.png', 'topic3_banana.png'),
    (G + 'slide23_topic3_ekf.gif', 'topic3_beacons.png'),
    (P + 'topic3_gate.png', 'topic3_gate.png'),
    (P + 'topic3_many_runs.png', 'topic3_many_runs.png'),
    (P + 'slide30_topic4_pf3.png', 'topic4_rooms.png'),
    (G + 'slide31_topic4_wheel.gif', 'topic4_wheel.png'),
    (G + 'slide37_topic8_track.gif', 'topic8_track.png'),
    (P + 'slide39_topic8_assoc.png', 'topic8_nearest.png'),
    (P + 'topic8_predicted.png', 'topic8_predicted.png'),
    (G + 'slide40_topic8_occ.gif', 'topic8_cupboard.png'),
    (P + 'topic8_future.png', 'topic8_corridor.png'),
    (P + 'topic10_views.png', 'topic10_views.png'),
    (P + 'topic10_time.png', 'topic10_time.png'),
    (G + 'slide44_topic9_smooth.gif', 'topic9_bend.png'),
    (G + 'slide45_topic9_spring.gif', 'topic9_springs.png'),
    (P + 'topic9_stiff.png', 'topic9_stiff.png'),
    (P + 'slide46_topic9_sparse.png', 'topic9_table.png'),
    (P + 'topic9_square.png', 'topic9_square.png'),
    (P + 'slide48_topic9_robust.png', 'topic9_wrong_loop.png'),
    (G + 'exercise_how_sure.gif', 'exercise.png'),
    (P + 'G11_motion.png', 'G11_motion.png'),
    (P + 'G11_beam.png', 'G11_beam.png'),
    (P + 'G14_unscented.png', 'G14_unscented.png'),
    (P + 'G18_mahalanobis.png', 'G18_mahalanobis.png'),
    (P + 'G19_names.png', 'G19_names.png'),
    (P + 'G21_peak.png', 'G21_peak.png'),
]
if do('frames'):
    for src, out in FRAMES:
        im = Image.open(os.path.join(ROOT, src))
        if im.mode in ('RGBA', 'P'):
            im = im.convert('RGBA')
            white = Image.new('RGBA', im.size, 'white')
            white.alpha_composite(im)
            im = white
        im.convert('RGB').quantize(160, dither=Image.Dither.NONE).save(FIG + out, optimize=True)
    # two frames of one animation side by side: following one thing
    for name, frames in (('steps', (13, 0)), ('slide', (8, 91)), ('lost', (0, 30))):
        im = Image.open(os.path.join(ROOT, G + f'topic10_{name}.gif'))
        W, H = im.size
        both = Image.new('RGB', (2 * W + 40, H), 'white')
        for i, k in enumerate(frames):
            im.seek(k)
            both.paste(im.convert('RGB'), (i * (W + 40), 0))
        both.quantize(200, dither=Image.Dither.NONE).save(FIG + f'topic10_{name}.png', optimize=True)
    print(len(FRAMES) + 3, 'pictures')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#C98A17', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B5BF')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })
    J = json.load(open(ROOT + '/C3/C3_part2_numbers.json'))
    HALF = (2.7, 1.95)
    WIDE = (4.25, 1.95)

    def axes(size, title, xl, left=0.3, bottom=0.62):
        f, ax = plt.subplots(figsize=size)
        f.subplots_adjust(left=left / size[0], right=1 - 0.1 / size[0], top=1 - 0.2 / size[1], bottom=bottom / size[1])
        ax.set_title(title)
        ax.set_xlabel(xl)
        ax.set_axisbelow(True)
        return f, ax

    def save(f, name):  # no tight box: charts side by side keep the same size
        f.savefig(FIG + name + '.pdf')
        plt.close(f)
        print(name)

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0, left=0.3):
        """lines. series: (label, x, y, colour[, line style[, width]])"""
        f, ax = axes(size, title, xl, left, 0.62 if leg else 0.42)
        for lab, x, y, col, *st in series:
            ax.plot(x, y, color=C[col], label=lab, ls=st[0] if st else '-', lw=st[1] if len(st) > 1 else 1.5)
        ax.set(xlim=xlim, ylim=ylim)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_xticks(list(xt))
        ax.set_yticks(list(yt))
        if leg:
            f.legend(loc='lower center', bbox_to_anchor=(0.5, 0), ncol=leg, handlelength=1.6, columnspacing=1.4)
        save(f, name)

    def bars(name, size, title, xl, labels, values, cols, fmt='{:.0f}', top=1.12, lw=0.66):
        f, ax = axes(size, title, xl, 0.1, 0.42 if xl else 0.24)
        ax.bar(range(len(values)), values, lw, color=[C[c] for c in cols])
        for i, v in enumerate(values):
            ax.text(i, v + 0.015 * max(values), fmt.format(v), ha='center', va='bottom', color=C['i'])
        ax.set_xticks(range(len(values)), labels)
        ax.tick_params(axis='x', length=0)
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.set_ylim(0, top * max(values))
        save(f, name)

    # C3.2
    h = J['bell']
    f, ax = axes(HALF, '2,000 measurements of the same wall', 'Measured distance (cm)', 0.1, 0.42)
    ax.bar(h['x'], h['h'], 1.0, color=C['s'], edgecolor='white', lw=0.2)
    ax.set_yticks([])
    ax.spines['left'].set_visible(False)
    ax.set_xlim(186, 234)
    ax.set_xticks(range(190, 231, 10))
    save(f, 'chart_bell')
    z = J['places']['zero']
    chart('chart_zero', WIDE, 'Probability of the right place', 'Answers of the sensor (the second one is wrong)', [('“it finds 80% of the doors”', range(7), z['0.8'], 't'), ('“it finds every door”', range(7), z['1.0'], 'a')], (0, 6), (0, 1), range(7), (0, 0.5, 1), 2)

    # C3.3
    t = J['two']['chart']
    chart('chart_two', WIDE, 'Where is the wall? High means likely', 'Distance (m)', [('ultrasonic', t['x'], t['a'], 't'), ('laser', t['x'], t['b'], 's'), ('together', t['x'], t['c'], 'a')], (1.6, 2.5), (0, 1.02 * max(t['c'])), np.arange(1.6, 2.51, 0.1).round(1), (), 3, 0.1)
    L = J['rounds']['line']
    chart('chart_rounds', WIDE, 'Calculated width in centimetres', 'Round. In rounds 9 to 12 the sensor is silent', [('width', [q[0] for q in L], [q[1] for q in L], 'a')], (0, 16), (0, 70), range(0, 17, 2), range(0, 61, 20))
    v = J['speed']['one']
    chart('chart_speed', HALF, 'Speed of the cart (m/s)', 'Time (s)', [('difference', v['t'], v['d'], 'l', '-', 0.9), ('truth', v['t'], v['v'], 's'), ('Kalman filter', v['t'], v['kv'], 'a')], (0, 10), (-1, 2.5), range(0, 11, 2), (-1, 0, 1, 2), 3)
    s = slice(20, 61)
    chart('chart_place', HALF, 'Place of the cart (m)', 'Time (s)', [('average of ten', v['t'][s], v['m'][s], 't'), ('truth', v['t'][s], v['x'][s], 's'), ('Kalman filter', v['t'][s], v['kx'][s], 'a')], (2, 6), (0, 4), range(2, 7), range(5), 3)
    f, A = plt.subplots(1, 3, figsize=(5.5, 1.6), sharey=True)
    f.subplots_adjust(left=0.3 / 5.5, right=1 - 0.05 / 5.5, top=1 - 0.2 / 1.6, bottom=0.38 / 1.6, wspace=0.12)
    for ax, (k, name, col) in zip(A, (('0.05', 'Too small: smooth and late', 't'), ('1.0', 'Good', 'k'), ('30', 'Too large: jumps around', 'a'))):
        ax.plot(v['t'], v['v'], color=C['l'])
        ax.plot(v['t'], J['speed']['three'][k], color=C[col], lw=1.2)
        ax.set(xlim=(0, 10), ylim=(-0.5, 1.8), xlabel='Time (s)')
        ax.set_title(name)
        ax.set_yticks((0, 0.5, 1, 1.5))
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    save(f, 'chart_three')
    q = J['speed']['tune']
    bars('chart_tune', WIDE, 'Error of the place in centimetres', 'Noise number of the movement: sigma of an unknown acceleration (m/s²)', [f'{r[0]:g}' for r in q], [100 * r[1] for r in q], ['k' if r[0] in (1, 3) else 's' for r in q], '{:.1f}')
    g = J['gyro']['one']
    chart('chart_gyro', WIDE, 'Error of the direction in degrees, one run', 'Time (s)', [('gyroscope alone', g['t'], g['g'], 't'), ('wheels alone', g['t'], g['w'], 'p'), ('filter', g['t'], g['f'], 'a')], (0, 60), (-5, 40), range(0, 61, 10), range(0, 41, 10), 3)
    S = J['surprises']
    bars('chart_surprises', WIDE, 'Surprises larger than two sigma, in percent (should be about 5)', '', ['right numbers', 'beacons “perfect”', 'wheels “perfect”', 'beacons “terrible”'], [100 * S[k]['over2'] for k in ('2', '3a', '4', '3b')], 'kaat')

    # C3.4
    q = J['guesses']['found']
    bars('chart_guesses', HALF, 'The robot found itself (percent)', 'Number of guesses', [f'{r[0]:,}' for r in q], [100 * r[1] + 1e-6 for r in q], 'a' * len(q))  # 82.5 is written as 83
    k = J['kidnapped']
    n = range(1, 1 + len(k['0.0']['median']))  # the first value is the error after step 1
    chart('chart_kidnapped', HALF, 'Error of the place (m)', 'Step (30: the robot is carried away)', [('no random guesses', n, k['0.0']['median'], 't'), ('5% random guesses', n, k['0.05']['median'], 'a')], (0, 140), (0, 10), range(0, 141, 20), range(0, 11, 2), 2)

    # C3.8
    p = J['prediction']
    chart('chart_future', WIDE, 'Error of the prediction in metres (median)', 'How far into the future (s)', [('“everybody goes on”', p['h'], p['moving'], 'a'), ('“everybody stands still”', p['h'], p['still'], 't')], (0, 4), (0, 3), range(5), range(4), 2)

    # Go deeper
    c = J['consistency']
    x = range(1, 101)
    chart('G15_nees', WIDE, 'NEES, average of 50 runs (expected: 2)', 'Step', [('sensor sigma 3 times too small', x, c['r_small']['curve'], 'a'), ('right', x, c['right']['curve'], 'k'), ('3 times too large', x, c['r_large']['curve'], 't'), *[('_', x, [b] * 100, 'g', ':', 0.9) for b in c['nees_bounds']]], (0, 100), (0, 16), range(0, 101, 20), range(0, 17, 4), 3)
    e = J['drawing']['neff']
    chart('G17_effective', WIDE, 'Effective number of guesses during the drive', 'Step', [('effective number', range(1, 1 + len(e)), e, 'a', '-', 1.1), ('half of 3,000', (0, 250), (1500, 1500), 'g')], (0, 250), (0, 3050), range(0, 251, 50), range(0, 3001, 1000), 2, 0.36)
