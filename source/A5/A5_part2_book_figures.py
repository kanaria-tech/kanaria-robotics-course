"""Figures of the book chapter A5_2: single frames of the animations, copies of the pictures, and the charts as vector graphics.

    .venv/bin/python A5/A5_part2_book_figures.py [frames] [charts]      -> ../book/fig/A5_2/

Needs the finished animations and pictures of A5, part 2, and A5_part2_chart_data.json (made by A5_part2_numbers.py).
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
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A5_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# ---------------------------------------------------------------- single frames: (animation, number of the frame, name in the book)
FRAMES = [
    ('slide05_topic3_ion', 40, 'topic3_ion'),
    ('slide10_topic3_bms', 0, 'topic3_balance'),
    ('slide17_topic4_gap', 0, 'topic4_gap'),
    ('topic4_turn', 0, 'topic4_turn'),
    ('slide18_topic4_pad', 0, 'topic4_pad'),
    ('slide19_topic4_ip', 50, 'topic4_ip_jet'),
    ('slide19_topic4_ip', 90, 'topic4_ip_bath'),
    ('slide20_topic4_drip', 0, 'topic4_drip'),
    ('topic4_breath', 53, 'topic4_breath_day'),
    ('topic4_breath', 0, 'topic4_breath_evening'),
    ('slide21_topic4_heat', 0, 'topic4_heat'),
    ('slide27_topic6_joints', 0, 'topic6_joints'),
    ('slide29_topic6_err', 0, 'topic6_errors'),
    ('slide30_topic6_iner', 40, 'topic6_inertia'),
]
COPIES = ['topic3_tank', 'topic3_board', 'topic3_way_home', 'topic3_danger', 'topic4_edge', 'topic4_dry_box', 'topic4_sun', 'slide24_topic6_links',
          'slide25_topic6_three', 'topic6_loop', 'topic6_matrix', 'G11_circuit', 'G15_fuse', 'G18_network',
          'exercise_panel_experiments', 'exercise_panel_run', 'simulation']


def save(im, out):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im)
    if im.width > 1400:
        im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
    im.convert('RGB').quantize(160, dither=Image.Dither.NONE).save(FIG + out + '.png', optimize=True)
    print(out, im.size)


if do('frames'):
    for gif, n, out in FRAMES:
        im = Image.open(os.path.join(ROOT, 'animations', 'A5_part2_' + gif + '.gif'))
        im.seek(n)
        save(im.convert('RGB'), out)
    for a in COPIES:
        save(Image.open(os.path.join(ROOT, 'pictures', 'A5_part2_' + a + '.png')), a.replace('slide24_', '').replace('slide25_', ''))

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
    J = json.load(open(os.path.join(ROOT, 'A5', 'A5_part2_chart_data.json')))
    W2, W1 = (2.62, 1.75), (4.3, 1.9)  # inches: two side by side, one alone
    num = lambda v: np.array([np.nan if x is None else float(x) for x in v])
    minus = lambda v, _: f'{v:,.10g}'.replace('-', '−')

    def chart(name, size, title, xl, series, xlim, ylim, xt=None, yt=None, leg=None, text=()):
        """series: (label, x, y, colour); leg: place of the legend; text: (x, y, words, colour, alignment)"""
        f, ax = plt.subplots(figsize=size)
        for q in series:
            x, y = num(q[1]), num(q[2])
            n = min(len(x), len(y))
            ax.plot(x[:n], y[:n], color=C[q[3]], label=q[0], ls=q[4] if len(q) > 4 else '-', lw=1.0 if q[3] == 'g' else 1.5)
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        if xt is not None:
            ax.set_xticks(xt)
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(minus))
        if yt is not None:
            ax.set_yticks(yt)
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(minus))
        if leg:
            ax.legend(loc=leg, handlelength=1.6, borderaxespad=0.2)
        for x, y, w, col, al in text:
            ax.text(x, y, w, color=C[col], ha=al, va='center', fontsize=7.2)
        f.savefig(FIG + 'chart_' + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print('chart_' + name)

    q = J['sag']['q']
    chart('sag', W2, 'Voltage of a 36 V battery', 'Used charge (percent)', [('', q, J['sag']['5'], 's'), ('', q, J['sag']['60'], 'a'), ('', [0, 100], [30, 30], 'g')], (0, 100), (26, 42), range(0, 101, 20), range(26, 43, 4),
          text=((55, 38.4, '5 A', 's', 'left'), (40, 32.4, '60 A', 'a', 'right'), (2, 29.0, 'lowest voltage of the device', 'g', 'left')))
    t = num(J['dip']['t'])
    chart('dip', W2, 'Voltage when two motors start (V)', 'Time in milliseconds, start at 0', [('', t, J['dip']['full'], 's'), ('', t, J['dip']['low'], 'a'), ('', [-50, 350], [9, 9], 'g')], (-50, 350), (8, 13), range(-50, 351, 100), range(8, 14),
          text=((200, 12.3, 'full battery', 's', 'left'), (200, 10.45, 'low battery', 'a', 'left'), (150, 8.7, 'computer needs 9 V', 'g', 'left')))
    v = J['speed']['v']
    chart('speed', W1, 'Energy for one kilometre (Wh)', 'Speed (m/s)', [('', v, J['speed']['all'], 'k'), ('', v, J['speed']['comp'], 'a'), ('', v, J['speed']['mot'], 't')], (0, 2.5), (0, 50), np.arange(0, 2.51, 0.5), range(0, 51, 10),
          text=((0.62, 29, 'sum', 'k', 'left'), (2.52, 4.2, 'always on', 'a', 'left'), (2.52, 17, 'driving', 't', 'left')))
    c = J['cold']
    chart('cold', W2, 'Voltage of the courier battery (V)', 'Taken out (Wh)', [('', c['x'], c['warm'], 's'), ('', c['x'], c['cold'], 'a'), ('', [0, 36], [18, 18], 'g')], (0, 36), (16, 26), range(0, 37, 6), range(16, 27, 2),
          text=((21, 22.6, 'warm', 's', 'left'), (7, 20.6, 'cold', 'a', 'left'), (1, 17.2, 'switches off', 'g', 'left')))
    chart('throttle', W2, 'Speed of the computer (percent)', 'Minutes after the start', [('', J['thr_t'], J['thr250']['s'], 's'), ('', J['thr_t'], J['thr400']['s'], 'a')], (0, 60), (0, 108), range(0, 61, 10), range(0, 101, 20),
          text=((30, 92, '25 °C outside', 's', 'left'), (30, 66, '40 °C outside', 'a', 'left')))
    p = J['trip']
    x = num(p['x']) / 1000
    chart('trip', W1, 'Energy in the gauge (Wh)', 'Distance from home (km)', [('', x, p['half_out'], 's'), ('', x, p['half_home'], 'a'), ('', x, p['rule_home'], 'k')], (0, 1.2), (0, 36), np.arange(0, 1.21, 0.2), range(0, 37, 6),
          text=((0.55, 31, 'way out', 's', 'left'), (0.42, 19.2, 'home, better rule', 'k', 'right'), (0.72, 7.4, 'home, turned at half', 'a', 'left')))
    # Go deeper
    chart('G11_step', W2, 'Voltage of one cell (V)', 'Time (s), load from 0 to 150 s', [('', J['step']['t'], J['step']['v'], 's')], (-30, 300), (3.3, 3.8), range(0, 301, 50), np.arange(3.3, 3.81, 0.1),
          text=((12, 3.56, 'R₀ at once', 'a', 'left'), (60, 3.43, 'R₁ slowly', 't', 'left')))
    chart('G12_ocv', W2, 'Resting voltage of one cell (V)', 'State of charge (percent)', [('', J['ocv']['s'], J['ocv']['nmc'], 't'), ('', J['ocv']['s'], J['ocv']['lfp'], 's')], (0, 100), (2.4, 4.4), range(0, 101, 20), np.arange(2.4, 4.41, 0.4),
          text=((55, 3.98, 'NMC', 't', 'right'), (60, 3.12, 'LFP', 's', 'left')))
    k = J['kal']
    chart('G12_kalman', W2, 'State of charge (percent)', 'Time (minutes)', [('', k['t'], k['true'], 'k'), ('', k['t'], k['cnt'], 'a'), ('', k['t'], k['kal'], 'i', (0, (2, 3)))], (0, 150), (-20, 100), range(0, 151, 30), range(-20, 101, 20),
          text=((62, 66, 'true, and filter (dots)', 'k', 'left'), (20, 30, 'only counted', 'a', 'left')))
    c = J['cccv']
    chart('G13_cccv', W2, 'Percent', 'Time (minutes)', [('', c['t'], c['s'], 's'), ('', c['t'], num(c['i']) * 100 / 4.5, 'a')], (0, 80), (0, 105), range(0, 81, 20), range(0, 101, 20),
          text=((22, 28, 'charge', 's', 'left'), (3, 91, 'current (of 4.5 A)', 'a', 'left')))
    c = J['stop']
    chart('G13_stop', W2, 'Time at work (percent)', 'Stop charging at (percent)', [('', c['s'], c['w5'], 's'), ('', c['s'], c['w20'], 'a')], (0, 100), (0, 70), range(0, 101, 20), range(0, 71, 10),
          text=((14, 60, 'way 5 minutes', 's', 'left'), (34, 36, 'way 20 minutes', 'a', 'left')))
    chart('G16_reserve', W2, 'Trips that end on the road (percent)', 'Reserve (Wh)', [('', J['res']['x'], J['res']['p'], 'a')], (0, 7), (0, 55), range(8), range(0, 51, 10))
    c = J['clamp']
    chart('G17_hit', W2, 'Largest force (N), robot of 40 kg', 'Speed (m/s)', [('', c['v'], c['wall'], 'a'), ('', c['v'], c['free'], 's')], (0, 1.5), (0, 1400), np.arange(0, 1.51, 0.5), range(0, 1401, 200),
          text=((0.72, 820, 'person at a wall', 'a', 'right'), (0.78, 70, 'person can move away', 's', 'left')))
    c = J['dew']
    T = num(c['T'])
    chart('G19_dew', W2, 'Water in the air (g/m³)', 'Temperature (°C)', [('', T, c['sat'], 's'), ('', T, c['h60'], 't'), ('', num(J['box']['T']), J['box']['w'], 'a')], (0, 40), (0, 50), range(0, 41, 10), range(0, 51, 10),
          text=((27.5, 37, 'the most that\nair can hold', 's', 'right'), (31, 14, '60% of it', 't', 'left'), (1, 17.5, 'closed box', 'a', 'left')))
