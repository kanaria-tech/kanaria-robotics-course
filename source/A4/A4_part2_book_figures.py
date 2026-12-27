"""Figures of the book chapter A4_2: single frames of the animations, copies of the pictures, and the charts, drawn again as vector graphics.

    .venv/bin/python A4/A4_part2_book_figures.py [frames] [charts]      -> ../book/fig/A4_2/

Needs the finished animations and pictures of A4, part 2, and A4_part2_numbers.json (made by A4_part2_numbers.py).
"""
import json
import math
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A4_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# ---------------------------------------------------------------- single frames: (animation, share of its length, name in the book)
FRAMES = [
    ('A4_part2_intro_springs', 0.0, 'intro_springs'),
    ('A4_part2_slide05_topic5_impact', 0.0, 'topic5_impact'),
    ('A4_part2_slide08_topic5_sea', 0.0, 'topic5_sea'),
    ('A4_part2_slide12_topic6_hyd', 0.0, 'topic6_oil'),
    ('A4_part2_slide14_topic6_air', 0.0, 'topic6_air'),
    ('A4_part2_slide15_topic6_mus', 0.0, 'topic6_muscle'),
    ('A4_part2_slide16_topic6_soft', 0.0, 'topic6_soft'),
    ('A4_part2_slide21_topic7_gr', 0.0, 'topic7_gripper'),
    ('A4_part2_slide22_topic7_suc', 0.0, 'topic7_suction'),
    ('A4_part2_slide23_topic7_und', 0.0, 'topic7_finger'),
    ('A4_part2_topic7_slip', 0.0, 'topic7_slip'),
    ('A4_part2_slide28_topic8_opener', 0.0, 'topic8_walker'),
    ('A4_part2_slide29_topic8_cnt', 0.0, 'topic8_bars'),
    ('A4_part2_topic8_pin', 0.0, 'topic8_pin'),
    ('A4_part2_slide31_topic8_four', 0.0, 'topic8_four'),
    ('A4_part2_slide32_topic8_cheb', 0.0, 'topic8_leg'),
    ('A4_part2_slide33_topic8_stew', 0.0, 'topic8_six_legs'),
    ('A4_part2_G20_third', 0.0, 'G20_third'),
]
PICTURES = [
    ('A4_part2_intro_things', 'intro_things'), ('A4_part2_topic5_ring', 'topic5_ring'), ('A4_part2_topic6_van', 'topic6_van'), ('A4_part2_topic6_strange', 'topic6_strange'),
    ('A4_part2_slide20_topic7_fric', 'topic7_friction'), ('A4_part2_slide24_topic7_hand', 'topic7_hand'), ('A4_part2_topic8_curves', 'topic8_curves'),
    ('A4_part2_slide35_topic8_six', 'topic8_count'), ('A4_part2_exercise_scene', 'simulation_scene'),
    ('A4_part2_exercise_panel_experiments', 'exercise_panel_experiments'), ('A4_part2_exercise_panel_run', 'exercise_panel_run'), ('A4_part2_G11_hit', 'G11_hit'), ('A4_part2_G12_ring', 'G12_ring'),
    ('A4_part2_G14_sea', 'G14_sea'), ('A4_part2_G14_twist', 'G14_twist'), ('A4_part2_G15_valve', 'G15_valve'), ('A4_part2_G16_braid', 'G16_braid'), ('A4_part2_G17_cups', 'G17_cups'),
    ('A4_part2_G19_finger', 'G19_finger'), ('A4_part2_G21_loop', 'G21_loop'), ('A4_part2_G21_dead', 'G21_dead'), ('A4_part2_G22_legs', 'G22_legs'),
    ('A4_part2_G23_vectors', 'G23_vectors'), ('A4_part2_G23_toggle', 'G23_toggle'),
]

PANEL = (240, 244, 247)


def find(name, ext):
    for d in ('animations', 'pictures'):
        f = os.path.join(ROOT, d, name + ext)
        if os.path.exists(f):
            return f
    sys.exit('missing: ' + name + ext)


if do('frames'):
    for gif, share, out in FRAMES:
        im = Image.open(find(gif, '.gif'))
        im.seek(min(im.n_frames - 1, int(share * im.n_frames)))
        im.convert('RGB').quantize(128, dither=Image.Dither.NONE).save(FIG + out + '.png', optimize=True)
    for a, b in PICTURES:
        im = Image.open(find(a, '.png'))
        if im.mode in ('RGBA', 'LA', 'P'):  # a transparent picture gets the light grey of the other ones
            im = im.convert('RGBA')
            pad = 60 if b == 'topic7_hand' else 0
            back = Image.new('RGBA', (im.width + 4 * pad, im.height + pad), PANEL + (255,))
            back.alpha_composite(im, (2 * pad, pad // 2))
            im = back
        im = im.convert('RGB')
        im.quantize(192, dither=Image.Dither.NONE).save(FIG + b + '.png', optimize=True)
    print(len(FRAMES) + len(PICTURES), 'pictures')

# ---------------------------------------------------------------- charts
if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })
    Q = json.load(open(os.path.join(ROOT, 'A4', 'A4_part2_numbers.json')))
    W1, W2 = 4.25, 2.7  # inches: one chart alone, two side by side

    def chart(name, size, title, xl, series, xlim, ylim, xt=None, yt=None, leg=0, zero=False):
        f, ax = plt.subplots(figsize=size)
        for lab, x, y, col, *st in series:
            n = min(len(x), len(y))
            ax.plot(x[:n], y[:n], color=C[col], label=lab, ls=st[0] if st else '-')
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        if zero:
            ax.axhline(0, color=C['g'], lw=0.6)
        if xt is not None:
            ax.set_xticks(xt)
        if yt is not None:
            ax.set_yticks(yt)
        if leg:
            ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.43 / (0.77 * size[1])), ncol=leg, handlelength=1.6, columnspacing=1.6)
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    R_ = range
    f_ = Q['feel']
    chart('chart_feel', (W1, 2.1), 'Torque at the joint (Nm)', 'Time (s)', [('real push', f_['t'], f_['real'], 'i'), ('shown by the current, small gear', f_['t'], f_['g6'], 's'), ('shown by the current, large gear', f_['t'], f_['g100'], 'a')], (0, 4), (-15, 15), R_(5), R_(-15, 16, 5), 3, True)
    s = Q['step']
    chart('chart_step', (W1, 2.1), 'Angle of the arm (degrees)', 'Time (s)', [('stiff joint', s['t'], s['stiff'], 'a'), ('joint with a spring', s['t'], s['sea'], 't'), ('order', s['t'], [30] * len(s['t']), 'g', '--')], (0, 1.4), (0, 50), None, R_(0, 51, 10), 3)
    m = Q['mus']
    chart('chart_muscle', (W1, 2.1), 'Pull of the muscle (newtons)', 'How much shorter it is (percent of its length)', [('6 bar', m['e'], m['6'], 'a'), ('4 bar', m['e'], m['4'], 'p'), ('2 bar', m['e'], m['2'], 's')], (0, 40), (0, 1600), R_(0, 41, 10), R_(0, 1601, 400), 3)
    n = np.array(Q['search']['n']) / 1000
    chart('chart_search', (W1, 2.0), 'Foot on the ground, for the leg with the best score (percent of the turn)', 'Legs that were tried (thousands)', [('', n, Q['search']['share'], 's')], (0, 80), (0, 60), R_(0, 81, 20), R_(0, 61, 10))
    chart('chart_G11_imf', (W1, 1.9), 'Impact mitigation factor', 'Gear ratio', [('', Q['imf']['g'], Q['imf']['xi'], 's')], (0, 140), (0, 1), R_(0, 141, 20), [0, .2, .4, .6, .8, 1])
    chart('chart_G13_loop', (W1, 2.3), 'Torque shown by the current (Nm)', 'Real push (Nm)', [('small gear, friction 0.3 Nm', f_['real'], f_['g6'], 's'), ('large gear, friction 4 Nm', f_['real'], f_['g100'], 'a')], (-15, 15), (-15, 15), R_(-15, 16, 5), R_(-15, 16, 5), 2)
    chart('chart_G14_shaped', (W1, 2.1), 'Angle of the arm (degrees)', 'Time (s)', [('one order', s['t'], s['sea'], 't'), ('two parts', s['t'], s['shaped'], 's'), ('two parts, frequency 25% wrong', s['t'], s['wrong'], 'p')], (0, 1.4), (0, 50), None, R_(0, 51, 10), 3)
    b = Q['bw']
    chart('chart_G14_limit', (W1, 2.0), 'Largest torque in the spring (Nm)', 'Changes of the torque per second (Hz)', [('spring 40 Nm/rad', b['f'], b['k40'], 't'), ('spring 400 Nm/rad', b['f'], b['k400'], 's')], (0, 16), (0, 100), R_(0, 17, 2), R_(0, 101, 20), 2)
    p = Q['pulley']
    chart('chart_G19_wheels', (W1, 2.1), 'Force on the object (newtons)', 'Radius of the outer wheel divided by the inner one', [('inner link', p['q'], p['f1'], 'a'), ('outer link', p['q'], p['f2'], 's')], (0.1, 0.7), (-10, 15), None, R_(-10, 16, 5), 2, True)
    chart('chart_G23_singular', (W1, 1.9), 'Smallest singular value of the matrix J', 'Turn of the plate about the vertical axis (degrees)', [('', Q['stew']['yaw'], Q['stew']['smin'], 'a')], (0, 90), (0, 0.8), R_(0, 91, 15), [0, .2, .4, .6, .8])

    # the reflex with a late signal
    f, ax = plt.subplots(figsize=(W1, 2.0))
    k = [0, 2, 3, 4]
    for i, (d, col) in enumerate((('0', 's'), ('20', 'p'), ('48', 'a'))):
        v = [Q['delay'][d][j] for j in k]
        ax.bar(np.arange(4) + (i - 1) * 0.26, v, 0.25, color=C[col], label=['no delay', '20 ms late', '48 ms late'][i])
        for x_, y_ in enumerate(v):
            ax.text(x_ + (i - 1) * 0.26, y_ + 0.1, str(y_), ha='center', va='bottom', color=C['i'])
    ax.set_xticks(range(4), ['1,000', '3,000', '5,000', '10,000'])
    ax.set(ylim=(0, 5.8), xlabel='GAIN (N/m)')
    ax.set_yticks([])
    ax.spines['left'].set_visible(False)
    ax.set_title('Things that survive, of five')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.28), ncol=3, handlelength=1.2)
    f.savefig(FIG + 'chart_G18_delay.pdf', bbox_inches='tight', pad_inches=0.02)

    # the five windows
    f, ax = plt.subplots(figsize=(W1 + 0.5, 1.9))
    up = lambda v: f'{math.ceil(round(v * 10, 6)) / 10:.1f}'.removesuffix('.0')  # rounded up: this force is enough
    W = [(nm, lo, hi, up(lo), f'{hi:,.0f}') for nm, lo, hi in Q['win']]
    for i, (nm, lo, hi, a_, b_) in enumerate(W):
        ax.barh(-i, hi - lo, 0.55, left=lo, color=C['s'])
        ax.text(lo / 1.08, -i, a_, ha='right', va='center', color=C['i'])
        ax.text(hi * 1.08, -i, b_, ha='left', va='center', color=C['i'])
    ax.set_xscale('log')
    ax.set(xlim=(0.5, 5000), xlabel='Force of each finger (newtons)')
    ax.set_xticks([1, 10, 100, 1000], ['1', '10', '100', '1,000'])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_yticks([-i for i in range(5)], [w[0] for w in W])
    ax.tick_params(axis='y', colors=C['i'], length=0)
    ax.grid(axis='x', color='#D9DEE2', lw=0.5)
    ax.set_axisbelow(True)
    ax.spines['left'].set_visible(False)
    f.savefig(FIG + 'chart_windows.pdf', bbox_inches='tight', pad_inches=0.02)
    print('chart_G18_delay, chart_windows')
