"""Figures of the book chapter B1_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python B1/B1_part2_book_figures.py [frames] [charts]      -> ../book/fig/B1_2/

Needs the finished animations and pictures of B1, part 2, and the two files B1_part2_chart_data.json (made by
B1_part2_animations_quadrotor.py ch) and B1_part2_chart_data_calculated.json (made by B1_part2_chart_data.py).
"""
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
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'B1_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# ---------------------------------------------------------------- pictures: (file, frame of an animation, name in the book)
A, P = 'animations/B1_part2_', 'pictures/B1_part2_'
FRAMES = [
    (P + 'opening_five.png', 0, 'opening_five'),
    (A + 'topic3_ground.gif', 0, 'topic3_ground'),
    (P + 'topic3_support.png', 0, 'topic3_support'),
    (A + 'slide06_topic3_tri.gif', 0, 'topic3_static'),
    (A + 'slide07_topic3_walk.gif', 0, 'topic3_dynamic'),
    (A + 'slide08_topic3_cap.gif', 0, 'topic3_capture'),
    (A + 'slide09_topic3_gait.gif', 0, 'topic3_gaits'),
    (P + 'slide11_topic3_many.png', 0, 'topic3_many'),
    (A + 'topic4_air.gif', 0, 'topic4_air'),
    (A + 'topic4_orders.gif', 0, 'topic4_orders'),
    (A + 'topic4_yaw.gif', 0, 'topic4_yaw'),
    (A + 'slide17_topic4_tilt.gif', 27, 'topic4_brake'),
    (P + 'topic4_lean.png', 0, 'topic4_lean'),
    (A + 'slide22_topic4_fail.gif', 50, 'topic4_failure'),
    (P + 'topic4_wings.png', 0, 'topic4_wings'),
    (A + 'slide28_topic5_skid.gif', 0, 'topic5_tracks'),
    (A + 'topic5_float.gif', 0, 'topic5_float'),
    (A + 'slide29_topic5_boat.gif', 46, 'topic5_river'),
    (P + 'topic5_aim.png', 0, 'topic5_aim'),
    (A + 'slide30_topic5_buoy.gif', 0, 'topic5_upright'),
    (A + 'topic5_thrusters.gif', 0, 'topic5_thrusters'),
    (P + 'topic5_pressure.png', 0, 'topic5_pressure'),
    (A + 'slide32_topic5_glide.gif', 0, 'topic5_glider'),
    (A + 'topic5_orbit.gif', 0, 'topic5_orbit'),
    (A + 'topic5_space.gif', 54, 'topic5_space'),
    (A + 'slide35_topic6_hand.gif', 0, 'topic6_hand'),
    (A + 'slide36_topic6_err.gif', 0, 'topic6_errors'),
    (A + 'slide39_topic8_soft.gif', 0, 'topic8_soft'),
    (A + 'slide40_topic8_grip.gif', 0, 'topic8_gripper'),
    (A + 'slide41_topic8_snake.gif', 0, 'topic8_snake'),
    (A + 'slide42_topic8_mod.gif', 0, 'topic8_modules'),
    (P + 'topic8_cubes.png', 0, 'topic8_cubes'),
    (A + 'slide46_simulation_ex2.gif', 0, 'exercise'),
    (P + 'exercise_panel_first.png', 0, 'exercise_panel_first'),
    (P + 'exercise_panel_run.png', 0, 'exercise_panel_run'),
    (P + 'G11_pressure.png', 0, 'G11_pressure'),
    (A + 'G12_wheel.gif', 0, 'G12_wheel'),
    (P + 'G13_phases.png', 0, 'G13_phases'),
    (P + 'G14_frames.png', 0, 'G14_frames'),
    (P + 'G16_circle.png', 0, 'G16_circle'),
    (P + 'G17_tube.png', 0, 'G17_tube'),
    (P + 'G18_ship.png', 0, 'G18_ship'),
    (P + 'G18_glide.png', 0, 'G18_glide'),
    (A + 'G19_arm.gif', 68, 'G19_arm'),
    (P + 'G20_ellipse.png', 0, 'G20_ellipse'),
    (P + 'G21_pieces.png', 0, 'G21_pieces'),
    (P + 'G21_segment.png', 0, 'G21_segment'),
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
    J = json.load(open(os.path.join(ROOT, 'B1', 'B1_part2_chart_data.json')))
    K = json.load(open(os.path.join(ROOT, 'B1', 'B1_part2_chart_data_calculated.json')))
    W1, W2 = 4.25, 2.7  # inches: one chart alone, two side by side

    def save(f, name):
        f.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print(name)

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0, low=-0.24, clip=True):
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
        save(f, name)

    def bars(name, size, title, rows, col, xmax, fmt):
        f, ax = plt.subplots(figsize=size)
        n = len(rows)
        ax.barh(range(n), [r[1] for r in rows][::-1], color=C[col], height=0.6)
        for i, r in enumerate(rows[::-1]):
            ax.text(r[1] + xmax * 0.012, i, fmt.format(r[1]), va='center', fontsize=7.4, color=C['i'], weight='medium')
        ax.set_yticks(range(n), [r[0] for r in rows][::-1], color=C['i'])
        ax.set(xlim=(0, xmax))
        ax.set_xticks([])
        ax.spines['bottom'].set_visible(False)
        ax.tick_params(length=0)
        ax.set_title(title)
        save(f, name)

    bars('chart_cost', (W1, 1.55), 'Cost of transport (smaller is better)',
         [('Electric car on a road', 0.03), ('Person walking', 0.20), ('Robot dog (Spot)', 0.73), ('Small drone (DJI Mini)', 1.36), ('Humanoid of 2000 (ASIMO)', 3.2)], 's', 3.6, '{:.2f}')
    d = K['late']
    chart('chart_step', (W2, 1.8), 'How long the step must be, in cm', 'How long the robot waits (s)', [('', d['t'], d['p'], 'a')], (0, 0.4), (0, 60), [0, .1, .2, .3, .4], range(0, 61, 20))
    d = K['froude']
    chart('chart_run', (W2, 1.8), 'Speed at which running begins, in m/s', 'Length of the leg (m)', [('', d['l'], d['v'], 't')], (0, 1), (0, 2.5), [0, .2, .4, .6, .8, 1], [0, .5, 1, 1.5, 2, 2.5])
    d = J['inner']
    q = {}
    for k in ('250', '25', '10'):
        i0 = next(i for i, v in enumerate(d['250']['t']) if v >= 0)
        q[k] = d[k]['a'][i0:]
    end = next((i for i, v in enumerate(q['10']) if v is None or abs(v) > 60), len(q['10']) - 1)
    t = d['250']['t'][i0:]
    chart('chart_rate', (W1, 2.0), 'Lean towards the goal in degrees (below 0: away from it)', 'Time after the order (s)',
          [('250 per second', t, q['250'], 's'), ('25 per second', t, q['25'], 't'), ('10 per second', t[: end + 1], q['10'][: end + 1], 'a')], (0, 2.5), (-60, 60), [0, .5, 1, 1.5, 2, 2.5], range(-60, 61, 20), 3)
    d = J['bat']
    chart('chart_battery', (W1, 1.8), 'Flight time in minutes', 'Mass of the battery (kg). The rest of the drone weighs 0.8 kg', [('', d['m'], d['t'], 'a')], (0, 3), (0, 70), [0, .4, .8, 1.2, 1.6, 2, 2.4, 2.8], range(0, 71, 10))
    d = K['foot']
    chart('G11_walk', (W1, 1.9), 'Speed of the body in m/s, push after 1.25 s', 'Time (s)', [('foot from the rule', d['t'], d['rule'], 'k'), ('same step every time', d['t'], d['same'], 'a')], (0, 4.5), (0, 4), range(5), range(5), 2)
    d = K['ret']
    chart('G12_map', (W1, 2.2), 'Square of the turning speed after the next impact', 'Square of the turning speed after this impact (rad²/s²)',
          [('slope 4°', d['x'], d['4'], 'k'), ('slope 2°', d['x'], d['2'], 't'), ('the same as before', d['x'], d['x'], 'l')], (0, 4), (0, 4), range(5), range(5), 3, -0.22)
    d = K['eig']
    chart('G15_rate', (W1, 1.9), 'Size of the largest eigenvalue. Below 1: stable', 'Corrections per second', [('largest eigenvalue', d['r'], d['a'], 'a'), ('limit', d['r'], [1] * len(d['r']), 'g')], (0, 60), (0.7, 1.3), range(0, 61, 10), [.7, .8, .9, 1, 1.1, 1.2, 1.3], 2)
    d = K['forward']
    chart('G17_forward', (W1, 1.8), 'Power for the air in watts, drone of 1.2 kg', 'Speed through the air (m/s)', [('', d['V'], d['P'], 'a')], (0, 20), (0, 200), range(0, 21, 5), range(0, 201, 50))
