"""Figures of the book chapter A5_1: single frames of the animations and the charts, drawn again as vector graphics.

    .venv/bin/python A5/A5_part1_book_figures.py [frames] [charts]      -> ../book/fig/A5_1/

Needs the finished animations and pictures of A5, part 1, and A5_part1_chart_data.json (made by A5_part1_numbers.py).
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
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A5_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# ---------------------------------------------------------------- single frames: (animation, number of the frame, name in the book)
FRAMES = [
    ('topic1_scales', 0, 'topic1_scales'),
    ('topic1_lever', 0, 'topic1_lever'),
    ('topic1_com_mast', 102, 'topic1_com_mast'),
    ('slide10_topic1_poly', 0, 'topic1_polygon'),
    ('topic1_brake_scales', 128, 'topic1_brake_scales'),
    ('slide11_topic1_tip', 0, 'topic1_tip'),
    ('slide12_topic1_curve', 0, 'topic1_slope_curve'),
    ('slide32_topic5_ramp', 0, 'topic5_ramp'),
    ('topic5_slide_or_tip', 0, 'topic5_slide_or_tip'),
    ('slide33_topic5_step', 0, 'topic5_step'),
    ('slide34_topic5_susp', 0, 'topic5_suspension'),
    ('topic5_slip', 0, 'topic5_slip'),
    ('topic2_pull_test', 0, 'topic2_pull_test'),
    ('slide05_topic1_bend', 0, 'topic2_bend'),
    ('topic2_bent_layers', 0, 'topic2_bent_layers'),
    ('slide18_topic2_layers', 0, 'topic2_layers'),
    ('topic2_play', 0, 'topic2_play'),
    ('topic7_resonance', 0, 'topic7_resonance'),
    ('topic7_crack', 0, 'topic7_crack'),
    ('topic7_screw', 0, 'topic7_screw'),
    ('slide28_topic7_cable', 0, 'topic7_cable'),
    ('slide38_simulation_ex1', 0, 'simulation'),
]
COPIES = ['topic1_balance_point', 'topic5_board', 'topic5_three_frames', 'topic5_contact', 'topic2_matmap', 'slide19_topic2_sheet', 'topic2_methods', 'topic2_print_rescue',
          'topic7_kirsch', 'topic7_corners', 'robot', 'G1_forces', 'G1_edges', 'G2_foot', 'G3_step', 'G4_curvature', 'G6_margin', 'G10_joint', 'exercise_panel_experiments', 'exercise_panel_run']
TOPO = (24, 28, 36, 78)  # four frames of the topology optimisation: rounds 2, 6, 14 and 56


def find(name, ext):
    for d in ('animations', 'pictures'):
        f = os.path.join(ROOT, d, 'A5_part1_' + name + ext)
        if os.path.exists(f):
            return f
    sys.exit('missing: ' + name + ext)


def save(im, out):
    im.convert('RGB').quantize(160, dither=Image.Dither.NONE).save(FIG + out + '.png', optimize=True)
    print(out, im.size)


if do('frames'):
    for gif, n, out in FRAMES:
        im = Image.open(find(gif, '.gif'))
        im.seek(n)
        save(im, out)
    for a in COPIES:
        save(Image.open(find(a, '.png')), a.replace('slide19_', ''))
    im = Image.open(find('topic2_topo', '.gif'))
    fr = []
    for q in TOPO:
        im.seek(q)
        fr.append(im.convert('RGB'))
    w, h = fr[0].size
    o = Image.new('RGB', (2 * w + 40, 2 * h + 30), 'white')
    [o.paste(f, ((i % 2) * (w + 40), (i // 2) * (h + 30))) for i, f in enumerate(fr)]
    save(o, 'topic2_topology')
    # the robot on the slide "Follow the weight down to the floor", with its numbers
    im = Image.open(os.path.join(ROOT, 'pictures', 'A5_part1_slide03_opening_stretch.png')).convert('RGBA')
    bg = Image.new('RGBA', im.size, 'white')
    save(Image.alpha_composite(bg, im), 'opening_stretch')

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
    J = json.load(open(os.path.join(ROOT, 'A5', 'A5_part1_chart_data.json')))
    W2, W1 = (2.62, 1.75), (4.3, 1.9)  # inches: two side by side, one alone
    num = lambda v: [float(x) for x in v]

    def chart(name, size, title, xl, series, xlim, ylim, xt=None, yt=None, leg=None, log='', text=()):
        """series: (label, x, y, colour); leg: place of the legend; text: (x, y, words, colour, alignment)"""
        f, ax = plt.subplots(figsize=size)
        for lab, x, y, col in series:
            ax.plot(x, y, color=C[col], label=lab)
        if 'x' in log:
            ax.set_xscale('log')
        if 'y' in log:
            ax.set_yscale('log')
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        if xt is not None:
            ax.set_xticks(xt)
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.10g}'.replace('-', '−')))
        if yt is not None:
            ax.set_yticks(yt)
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.10g}'))
        if log:
            ax.minorticks_off()
        if leg:
            ax.legend(loc=leg, handlelength=1.6, borderaxespad=0.2)
        for x, y, w, col, al in text:
            ax.text(x, y, w, color=C[col], ha=al, va='center', fontsize=7.2)
        f.savefig(FIG + 'chart_' + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(f)
        print('chart_' + name)

    chart('payload', W2, 'Mass that the hand can carry (kg)', 'Distance from the shoulder (m)', [('', num(J['pay']['r']), J['pay']['m'], 's')], (0.2, 1), (0, 30), np.arange(0.2, 1.01, 0.2), range(0, 31, 10))
    chart('limit', W2, 'Braking at which the back wheels lift (m/s²)', 'Height of the load (m)', [('load 5 kg', num(J['lim']['h']), J['lim']['a5'], 's'), ('load 10 kg', num(J['lim']['h']), J['lim']['a10'], 'a')], (0.2, 1.4), (0, 14), np.arange(0.2, 1.41, 0.2), range(0, 15, 2), 'upper right')
    chart('step', W2, 'Push divided by load', 'Height of the step / radius of the wheel', [('', num(J['step']['q']), J['step']['f'], 'a')], (0, 0.7), (0, 4), np.arange(0, 0.71, 0.1), range(5))
    chart('slip', W1, 'Friction that the tyre can use (example)', 'Slip of the wheel (percent)', [('dry asphalt', num(J['slip']['s']), J['slip']['dry'], 'i'), ('wet asphalt', num(J['slip']['s']), J['slip']['wet'], 's'), ('ice', num(J['slip']['s']), J['slip']['ice'], 't')], (0, 100), (0, 1), range(0, 101, 20), np.arange(0, 1.01, 0.2),
          text=((62, 0.92, 'dry asphalt', 'i', 'center'), (62, 0.56, 'wet asphalt', 's', 'center'), (62, 0.16, 'ice', 't', 'center')))
    n = J['cost']['n']
    chart('cost', W1, 'Example: cost of one piece in euros', 'Number of pieces', [('', n, J['cost']['pr'], 't'), ('', n, J['cost']['cnc'], 's'), ('', n, J['cost']['mold'], 'a')], (1, 10000), (0.5, 10000), (1, 10, 100, 1000, 10000), (1, 10, 100, 1000, 10000), log='xy',
          text=((1.3, 3.6, '3D printing', 't', 'left'), (1.6, 100, 'milling', 's', 'left'), (12, 1100, 'injection moulding', 'a', 'left')))
    x = np.linspace(0.05, 5, 300)
    chart('frequency', W2, 'Natural frequency (Hz)', 'Bending under its own load (mm)', [('', x, 15.76 / np.sqrt(x), 's')], (0, 5), (0, 50), range(6), range(0, 51, 10))
    q = num(J['amp']['q'])
    chart('damping', W2, 'Movement of camera / movement of floor', 'Shaking frequency / natural frequency', [('little damping', q, J['amp']['a'], 'a'), ('more damping', q, J['amp']['b'], 's')], (0, 3), (0, 11), np.arange(0, 3.01, 0.5), range(0, 11, 2), 'upper right')
    chart('fatigue', W1, 'Swinging stress that a part survives (MPa)', 'Number of loads until it breaks', [('', 10 ** np.array(num(J['sn']['l'])), J['sn']['al'], 'a'), ('', 10 ** np.array(num(J['sn']['l'])), J['sn']['st'], 'g')], (1e3, 1e9), (0, 300), None, range(0, 301, 50), log='x',
          text=((4e6, 215, 'simple steel (typical)', 'g', 'left'), (1.1e4, 125, 'aluminium 6061-T6', 'a', 'left')))
    f = num(J['vib']['f'])
    f1, axs = plt.subplots(1, 2, figsize=(5.4, 1.6), sharey=True)
    for ax, k, col, t in ((axs[0], 'sh', 's', 'New bearing: shaft and gear'), (axs[1], 'sw', 'a', 'Worn bearing: the knocks are new')):
        ax.plot(f, J['vib'][k], color=C[col], lw=1.1)
        ax.set(xlim=(0, 400), ylim=(0, 0.5), xlabel='Frequency (Hz)')
        ax.set_title(t)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    axs[0].text(33, 0.42, 'shaft, 25', color=C['g'])
    axs[0].text(292, 0.24, 'gear, 300', color=C['g'], ha='right')
    for v, y in ((64, 0.13), (128, 0.17), (193, 0.39), (257, 0.20)):
        axs[1].text(v, y, str(v), color=C['i'], ha='center')
    f1.savefig(FIG + 'chart_bearing.pdf', bbox_inches='tight', pad_inches=0.02)
    # Go deeper
    d = np.linspace(-15, 26.5, 200)
    lim = 9.81 * (0.15 / 0.3012 * np.cos(np.radians(d)) - np.sin(np.radians(d)))
    chart('G1_slope', W2, 'Largest braking (m/s²)', 'Slope in degrees, positive = downhill', [('', d, lim, 't')], (-15, 27), (0, 8), range(-15, 26, 5), range(0, 9, 2))
    v = num(J['fall']['v'])
    # each curve has only the runs in which the robot comes back, so it ends where the robot begins to fall
    chart('G1_fall', W2, 'Largest tilt (degrees)', 'Speed when the braking starts (m/s)', [('', [0.5, 2.5], [26.5, 26.5], 'g')] + [('', v[: len(J['fall'][k])], J['fall'][k], col) for k, col in (('a10', 'a'), ('a7', 's'))], (0.5, 2.5), (0, 30), np.arange(0.5, 2.51, 0.5), range(0, 31, 5),
          text=((1.62, 19, '10 m/s²', 'a', 'right'), (2.14, 17, '7 m/s²', 's', 'left'), (0.54, 28, 'balance point', 'g', 'left')))
    u = np.linspace(0, math.pi / 2, 100)
    chart('G2_ellipse', W2, 'Grip left for steering (percent)', 'Grip used for braking (percent)', [('', 100 * np.sin(u), 100 * np.cos(u), 's')], (0, 100), (0, 105), range(0, 101, 20), range(0, 101, 20))
    z = num(J['sink']['z'])
    chart('G3_sink', W2, 'Pressure that dry sand carries (kPa)', 'Sinkage (mm)', [('plate 2 cm wide', z, J['sink']['b2'], 'a'), ('plate 10 cm wide', z, J['sink']['b10'], 's')], (0, 40), (0, 900), range(0, 41, 10), range(0, 901, 300), 'upper left')
    chart('G5_fibre', W2, 'Stiffness of one layer (GPa)', 'Angle between pull and fibres (degrees)', [('', num(J['ply']['t']), J['ply']['E'], 'i')], (0, 90), (0, 140), range(0, 91, 15), range(0, 141, 20))
    x = np.linspace(0.1, 6, 300)
    chart('G6_notch', W2, 'Stress at the tip / stress in the plate', 'Radius at the tip (mm)', [('depth 5 mm', x, 1 + 2 * np.sqrt(5 / x), 'a'), ('depth 1 mm', x, 1 + 2 * np.sqrt(1 / x), 's')], (0, 6), (0, 16), range(7), range(0, 17, 4), 'upper right')
    e = num(J['env']['f'])
    chart('G10_envelope', W1, 'Spectrum of the envelope, worn bearing', 'Frequency (Hz)', [('', e, J['env']['s'], 'a')], (0, 400), (0, 0.2), range(0, 401, 50), np.arange(0, 0.21, 0.05), text=((72, 0.16, '64 Hz: the knocks', 'i', 'left'), (128, 0.034, '128', 'i', 'center')))
