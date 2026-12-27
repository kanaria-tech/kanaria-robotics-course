"""Figures of the book chapter A4_1: single frames of the animations and the charts, drawn again as vector graphics.

    .venv/bin/python A4/A4_part1_book_figures.py [frames] [charts]      -> ../book/fig/A4_1/

Needs the finished animations and pictures of A4, part 1, and A4_part1_numbers.json (made by A4_part1_numbers.py).
"""
import json
import math
import os
import shutil
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A4_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# ---------------------------------------------------------------- single frames: (animation, share of its length, name in the book)
FRAMES = [
    ('A4_part1_intro_torque_door', 0.0, 'intro_door'),
    ('A4_part1_intro_chain', 0.0, 'intro_chain'),
    ('A4_part1_topic1_brushed_open', 0.0, 'topic1_brushed_open'),
    ('A4_part1_slide06_topic1_brush', 0.0, 'topic1_commutator'),
    ('A4_part1_topic1_bldc_open', 0.0, 'topic1_bldc_open'),
    ('A4_part1_slide10_topic1_bldc', 0.0, 'topic1_field'),
    ('A4_part1_slide11_topic1_step', 0.985, 'topic1_stepper'),
    ('A4_part1_slide17_topic2_pwm', 0.0, 'topic2_pwm'),
    ('A4_part1_slide20_topic2_foc', 0.44, 'topic2_foc'),
    ('A4_part1_topic3_gear_lever', 0.0, 'topic3_lever'),
    ('A4_part1_topic3_gearmotor_open', 0.6, 'topic3_gearmotor_open'),
    ('A4_part1_slide28_topic3_other', 0.0, 'topic3_other'),
    ('A4_part1_slide29_topic3_back', 0.0, 'topic3_backlash'),
    ('A4_part1_topic3_push', 0.0, 'topic3_push'),
    ('A4_part1_slide38_simulation_ex1', 0.0, 'simulation'),
]
COPIES = [('A4_part1_topic1_loop', 'topic1_loop'), ('A4_part1_G5_axes', 'G5_axes'), ('A4_part1_G10_points', 'G10_points'), ('A4_part1_simulation_start', 'simulation_start'),
          ('A4_part1_exercise_panel_experiments', 'exercise_panel_experiments'), ('A4_part1_exercise_panel_run', 'exercise_panel_run')]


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
        print(out, im.size)
    # the four states of the H-bridge: one frame each. The animation has 4 x 34 frames and begins with number 20 of them
    im = Image.open(find('A4_part1_slide16_topic2_hb', '.gif'))
    assert im.n_frames == 136
    w, h, gap = im.width, im.height, 16
    four = Image.new('RGB', (2 * w + gap, 2 * h + gap), 'white')
    for i, k in enumerate((10, 30, 50, 90)):  # forwards, backwards, brake (the rotor still turns), never
        im.seek(k)
        four.paste(im.convert('RGB'), ((i % 2) * (w + gap), (i // 2) * (h + gap)))
    d = ImageDraw.Draw(four)
    letter = ImageFont.truetype(os.path.join(os.path.dirname(ROOT), 'book', 'fonts', 'FiraSans-Medium.ttf'), 60)
    for i, q in enumerate('abcd'):
        d.text(((i % 2) * (w + gap) + w - 40, (i // 2) * (h + gap) + h - 34), q, font=letter, fill='#667480', anchor='rs')
    four.quantize(128, dither=Image.Dither.NONE).save(FIG + 'bridge.png', optimize=True)
    for a, b in COPIES:
        shutil.copy(find(a, '.png'), FIG + b + '.png')
        if 'panel' in b:  # few colours: a quarter of the size
            Image.open(FIG + b + '.png').convert('RGB').quantize(128, dither=Image.Dither.NONE).save(FIG + b + '.png', optimize=True)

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
    J = json.load(open(os.path.join(ROOT, 'A4', 'A4_part1_chart_data.json')))
    Q = json.load(open(os.path.join(ROOT, 'A4', 'A4_part1_numbers.json')))
    R, K, U, RTH, TAU, ETA, RW = 1.2, 0.05, 24.0, 5.2, 26.0, 0.8, 0.1
    W1, W2 = 4.25, 2.7  # inches: one chart alone, two side by side

    def chart(name, size, title, xl, series, xlim, ylim, xt=None, yt=None, leg=0, comma=False):
        f, ax = plt.subplots(figsize=size)
        for lab, x, y, col, *st in series:
            ax.plot(x, y, color=C[col], label=lab, ls=st[0] if st else '-', clip_on=True)
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        if xt is not None:
            ax.set_xticks(xt)
        if yt is not None:
            ax.set_yticks(yt)
        if comma:
            ax.xaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter('{x:,.0f}'))
        if leg:
            ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.43 / (0.77 * size[1])), ncol=leg, handlelength=1.6, columnspacing=1.6)
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    def columns(name, size, title, labels, val, col, fmt='{:.0f}', xl='', hi=1.18):
        f, ax = plt.subplots(figsize=size)
        b = ax.bar(range(len(val)), val, 0.72, color=C[col])
        for i, v in enumerate(val):
            ax.text(i, v + max(val) * 0.025, fmt.format(v), ha='center', va='bottom', color=C['i'])
        ax.set_xticks(range(len(val)), labels)
        ax.set(ylim=(0, max(val) * hi), xlabel=xl)
        ax.tick_params(axis='x', colors=C['i'])
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.set_title(title)
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    rpm = np.linspace(0, 4584, 200)
    w = rpm * 2 * math.pi / 60
    T = K * (U - K * w) / R
    chart('chart_line', (W2, 1.75), 'Torque (Nm) at 24 volts', 'Speed (turns per minute)', [('', rpm, T, 'a')], (0, 4600), (0, 1), range(0, 4001, 1000), [0, .25, .5, .75, 1], comma=True)
    chart('chart_power', (W2, 1.75), 'Mechanical power (watts)', 'Speed (turns per minute)', [('', rpm, T * w, 'k')], (0, 4600), (0, 125), range(0, 4001, 1000), [0, 30, 60, 90, 120], comma=True)
    t = np.linspace(0, 60, 300)
    heat = lambda I: 25 + I * I * R * RTH * (1 - np.exp(-t / TAU))
    chart('chart_heat', (W1, 2.3), 'Temperature of the winding in °C', 'Time (s)',
          [('10 A', t, heat(10), 'a'), ('6 A', t, heat(6), 'p'), ('4 A, continuous', t, heat(4), 's'), ('2 A', t, heat(2), 'g'), ('limit', t, 0 * t + 125, 'i')], (0, 60), (0, 200), range(0, 61, 10), range(0, 201, 50), 5)
    a = np.linspace(0, 360, 721)
    six = 100 * np.cos(np.radians((a % 60) - 30))
    chart('chart_six', (W1, 1.8), 'Torque in percent of the maximum', 'Angle of the field (degrees)',
          [('six-step control', a, six, 'p'), ('FOC, three smooth currents, same average', a, 0 * a + 95.5, 's')], (0, 360), (70, 105), range(0, 361, 60), range(70, 101, 10), 2)
    v = np.linspace(0, 3, 301)
    push = lambda G: ETA * G / RW * K * (U - K * G * v / RW) / R
    chart('chart_gears', (W1, 2.3), 'Force of one wheel (newtons), motor at 24 volts', 'Speed of the robot (m/s)',
          [('gear 10', v, push(10), 'a'), ('gear 30', v, push(30), 's'), ('gear 60', v, push(60), 't'), ('needed on the ramp', v, 0 * v + 40.8, 'i')], (0, 3), (0, 500), np.arange(0, 3.1, .5), range(0, 501, 100), 4)
    columns('chart_cycle', (W2, 1.75), 'Current of one motor (amperes)', ['door sill\n5 s', 'ramp\n10 s', 'flat\n45 s'], [8, 3.4, 0.6], 'a', '{:.1f}')
    g = ['15', '20', '25', '30', '40', '60', '100']
    columns('chart_valley_heat', (W2, 1.75), 'Hottest temperature of the winding (°C)', g, [81, 58, 47, 41, 35, 31, 28], 'a', xl='Gear ratio')
    columns('chart_valley_time', (W2, 1.75), 'Time to the top (seconds)', g, [6.5, 6.1, 6.0, 5.9, 5.8, 7.6, 12.2], 's', '{:.1f}', xl='Gear ratio')

    # Go deeper
    q = Q['g1']
    chart('chart_G1_efficiency', (W1, 2.1), 'Power (watts) and efficiency (percent) at 24 volts', 'Speed (turns per minute)',
          [('power', q['rpm'], q['P'], 'k'), ('efficiency', q['rpm'], q['eff'], 'a')], (0, 4600), (0, 125), range(0, 4001, 1000), [0, 30, 60, 90, 120], 2, True)
    q = Q['g3']
    chart('chart_G3_two_bodies', (W1, 2.2), 'Temperature at 6 A in °C', 'Time (s)',
          [('winding, one body', q['t'], q['one'], 'p'), ('winding, two bodies', q['t'], q['w'], 'a'), ('housing', q['t'], q['h'], 's'), ('limit', [0, 300], [125, 125], 'i')], (0, 300), (0, 200), range(0, 301, 60), range(0, 201, 50), 4)
    ms = np.linspace(0, 10, 200)
    chart('chart_G4_voltage', (W1, 1.8), 'Voltage of a capacitor of 1,000 µF that receives 54 W', 'Time (ms)', [('', ms, np.sqrt(576 + 2 * 53.9 * ms), 'a')], (0, 10), (20, 45), range(0, 11, 2), range(20, 46, 5))
    q = Q['g7']
    chart('chart_G7_best_ratio', (W1, 1.9), 'Acceleration on the flat (m/s²), 0.2 Nm per motor', 'Gear ratio', [('', q['G'], q['a'], 's')], (0, max(q['G'])), (0, 4), range(0, 201, 20), range(0, 5))
    e = np.linspace(50, 100, 200)
    chart('chart_G9_back', (W1, 1.9), 'Backward efficiency (percent)', 'Forward efficiency (percent)',
          [('backwards', e, 200 - 1e4 / e, 'a'), ('equal in both directions', e, e, 'i', '--')], (50, 100), (0, 100), range(50, 101, 10), range(0, 101, 20), 2)
