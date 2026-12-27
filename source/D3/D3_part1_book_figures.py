"""Figures of the book chapter D3_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python D3/D3_part1_book_figures.py [frames] [panel] [charts]      -> ../book/fig/D3_1/

Needs the finished animations and pictures of D3, part 1, and the three number files that the slides use, too:
D3_part1_calculations.json, D3_part1_toy_vla_seeds.json, D3_part1_webots_measurements.json.
hero.jpg (the opening picture) is older and is not made here."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D3_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
P = 'D3_part1_'

# (picture, name in the book)
PICTURES = [
    ('topic1_tokens.png', 'topic1_tokens.png'),
    ('topic1_point.png', 'topic1_point.png'),
    ('topic2_drift.png', 'topic2_drift.png'),
    ('topic2_ruler.png', 'topic2_ruler.png'),
    ('slide19_topic2_mean.png', 'topic2_mean.png'),
    ('topic3_six.png', 'topic3_six.png'),
    ('topic4_rates.png', 'topic4_rates.png'),
    ('end_zero.png', 'end_zero.png'),
    ('G2_frames.png', 'G2_frames.png'),
    ('G4_field.png', 'G4_field.png'),
    ('G8_symmetry.png', 'G8_symmetry.png'),
]
# (animation, number of the frame, name in the book); frame 0 shows the end of the story
FRAMES = [
    ('slide04_opening_say', 0, 'opening_say.png'),
    ('slide06_topic1_next', 0, 'topic1_next.png'),
    ('slide07_topic1_patch', 0, 'topic1_patch.png'),
    ('slide08_topic1_attn', 0, 'topic1_attn.png'),
    ('topic1_loop', 0, 'topic1_loop.png'),
    ('slide15_topic2_bins', 0, 'topic2_bins.png'),
    ('slide17_topic2_slow', 0, 'topic2_slow.png'),
    ('slide18_topic2_dct', 0, 'topic2_dct.png'),
    ('topic2_arrow', 0, 'topic2_arrow.png'),
    ('slide22_topic2_chunk', 0, 'topic2_chunk.png'),
    ('topic3_hand', 0, 'topic3_hand.png'),
    ('slide40_simulation_cake', 0, 'end_cake.png'),
]


FLOW = [20, 44, 0]  # flow matching: after the first step, after seven steps, at the end


def white(im):
    im = im.convert('RGBA')
    w = Image.new('RGBA', im.size, 'white')
    w.alpha_composite(im)
    return w.convert('RGB')


def save(im, out):
    im.quantize(200, dither=Image.Dither.NONE).save(FIG + out, optimize=True)


def frame(name, k):
    im = Image.open(f'{ROOT}/animations/{P}{name}.gif')
    im.seek(min(im.n_frames - 1, k))
    return white(im)


if do('frames'):
    for f, out in PICTURES:
        save(white(Image.open(f'{ROOT}/pictures/{P}{f}')), out)
    for a, k, out in FRAMES:
        save(frame(a, k), out)
    # flow matching: three moments side by side, without the title and the last line of the animation
    im = Image.open(f'{ROOT}/animations/{P}slide20_topic2_flow.gif')
    parts = []
    for k in FLOW:
        im.seek(k)
        parts.append(white(im).crop((0, 95, 1240, 560)))
    w, h = parts[0].size
    strip = Image.new('RGB', (3 * w + 40, h), 'white')
    for i, q in enumerate(parts):
        strip.paste(q, (i * (w + 20), 0))
    save(strip.resize((1900, round(1900 * h / (3 * w + 40))), Image.LANCZOS), 'topic2_flow.png')
    print(len(PICTURES) + len(FRAMES) + 1, 'pictures')

if do('panel'):  # the control panel of the exercise, from D3_shared_panel_pictures.py
    for k in ('first', 'run'):
        im = white(Image.open(f'{ROOT}/pictures/{P}exercise_panel_{k}.png'))
        save(im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS), f'exercise_panel_{k}.png')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B5BF')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['i'], 'ytick.color': C['g'],
        'xtick.major.width': 0, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False,
    })
    rd = lambda n: json.load(open(f'{ROOT}/D3/D3_part1_{n}.json'))
    N, T, W = rd('calculations'), rd('toy_vla_seeds'), rd('webots_measurements')

    def bars(name, size, title, xl, labels, series, top, f=None, spread=None):
        """series: (label, values, colour). spread: for each series the lowest and the highest value of all runs"""
        fig, ax = plt.subplots(figsize=size)
        leg = len(series) > 1
        fig.subplots_adjust(left=0.08 / size[0], right=1 - 0.08 / size[0], top=1 - 0.22 / size[1], bottom=((0.22 if xl else 0) + (0.2 if leg else 0) + (0.36 if any('\n' in q for q in labels) else 0.24)) / size[1])
        n, w = len(series), 0.8 / len(series)
        for j, (lab, v, col) in enumerate(series):
            x = [i + (j - (n - 1) / 2) * w for i in range(len(v))]
            ax.bar(x, v, w * 0.94, color=C[col], label=lab)
            for i, q in enumerate(v):
                y = q
                if spread:
                    lo, hi = spread[j][i]
                    ax.plot([x[i], x[i]], [lo, hi], color=C['i'], lw=0.8)
                    y = max(q, hi)
                ax.text(x[i], y + top * 0.015, (f.format(q) if f else str(int(q + 0.5))), ha='center', va='bottom', fontsize=6.8, color=C['i'], fontweight='medium')
        ax.set_xticks(range(len(labels)), labels)
        ax.set(ylim=(0, top), xlim=(-0.55, len(labels) - 0.45), xlabel=xl)
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.set_title(title)
        if leg:
            fig.legend(loc='lower center', bbox_to_anchor=(0.5, -0.01), ncol=n, handlelength=1, handleheight=0.9, columnspacing=1.5)
        fig.savefig(FIG + name + '.pdf')
        plt.close(fig)
        print(name)

    STEPS = ['1', '2', '3', '5', '10', '20']
    DEM = ['5', '10', '25', '50', '100', '200']
    hit, net = N['vase']['hit'], N['flow']['hit']
    span = lambda k: (T[k]['lo'], T[k]['hi'])
    bars('chart_web', (3.3, 1.9), 'Successful trials (%)', '', ['Tasks from the training', 'New things, backgrounds, rooms'], [('RT-1: robot recordings', [92, 32], 'a'), ('RT-2: first the web, then the robot', [91, 62], 't')], 104)
    bars('chart_steps', (3.3, 1.8), 'Paths that hit the vase (%)', 'Number of steps', STEPS, [('', [hit[k] for k in STEPS], 'a')], 112)
    bars('chart_steps_network', (3.9, 2.1), 'Paths that hit the vase (%)', 'Number of steps', STEPS, [('exact arrows', [hit[k] for k in STEPS], 's'), ('trained network, mean of 5', [net[k][0] for k in STEPS], 'a')], 112, '{:.1f}')
    bars('chart_transfer', (4.1, 2.2), 'Successful trials with the new robot (%)', 'Demonstrations with the new robot', DEM, [('A: practised with five other robots', [T['A_' + k]['mean'] for k in DEM], 's'), ('B: started from zero', [T['B_' + k]['mean'] for k in DEM], 'a')], 108, spread=[[span('A_' + k) for k in DEM], [span('B_' + k) for k in DEM]])
    F = ['before', 'all', 'head', 'mixed']
    bars('chart_forget', (4.1, 2.1), 'Successful trials after fine-tuning (%)', '', ['Before', 'All parameters', 'Only the output', 'All, old examples\nmixed in'], [('new robot', [T[k + '_new']['mean'] for k in F], 's'), ('old robots', [T[k + '_old']['mean'] for k in F], 't')], 110, spread=[[span(k + '_new') for k in F], [span(k + '_old') for k in F]])
    bars('chart_turn', (3.5, 1.9), 'Seconds until all candles burn (limit 60)', 'Movements per answer', ['1', '5', '10', '25', '50'], [('', [W['turn6_chunk' + k]['3'][1] for k in ('1', '5', '10', '25', '50')], 'a')], 68, '{:.1f}')
    bars('chart_share', (4.1, 2.0), 'Successful trials (%)', '', ['Bridge arm (Stanford)', 'Bridge arm (Berkeley)', 'Google robot'], [('small, own data', [40, 30, 92], 's'), ('small, shared data', [27, 27, 73], 'a'), ('55 billion, shared data', [50, 30, 91], 't')], 106)
    E = ['10', '25', '50', '100', '200']
    bars('chart_symmetry', (3.7, 2.0), 'Mean error on new scenes (mm)', 'Examples', E, [('ordinary network', [N['sym'][k][0] for k in E], 'a'), ('with the turn', [N['sym'][k][2] for k in E], 's')], 57, '{:.1f}')

    # hours of experience, logarithmic
    fig, ax = plt.subplots(figsize=(4.1, 1.35))
    fig.subplots_adjust(left=1.55 / 4.1, right=1 - 0.75 / 4.1, top=1 - 0.22 / 1.35, bottom=0.05)
    v = [N['data']['reading_hours'] * 1e9, 402730, 10000]
    ax.barh([2, 1, 0], v, 0.62, color=C['t'])
    for y, q, s in zip([2, 1, 0], v, ['1,040,000,000', '402,730', '10,000']):
        ax.text(q * 1.25, y, s, va='center', fontsize=6.8, color=C['i'], fontweight='medium')
    ax.set_xscale('log')
    ax.set(xlim=(1, 1.1e9), ylim=(-0.5, 2.5))
    ax.set_xticks([])
    ax.minorticks_off()
    ax.set_yticks([2, 1, 0], ['Reading of a language model', 'Films of people (GR00T 2)', r'Robot movements ($\pi_0$)'])
    ax.tick_params(axis='y', length=0, labelcolor=C['i'])
    ax.spines['bottom'].set_visible(False)
    ax.set_title('Hours, on a logarithmic scale')
    fig.savefig(FIG + 'chart_hours.pdf')
    print('chart_hours')
