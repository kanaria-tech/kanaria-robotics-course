"""Figures of the book chapter D3_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python D3/D3_part2_book_figures.py [frames] [panel] [charts]      -> ../book/fig/D3_2/

Needs the finished animations and pictures of D3, part 2, and the five number files that the slides use, too:
D3_part2_calculations.json, _lemon_network.json, _pushing_repeated.json, _toy_vla_seeds.json, _webots_measurements.json."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'D3_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
P = 'D3_part2_'

# (picture, name in the book)
PICTURES = [
    ('topic5_rules.png', 'topic5_rules.png'),
    ('topic5_sees.png', 'topic5_sees.png'),
    ('topic5_horizon.png', 'topic5_horizon.png'),
    ('topic6_places.png', 'topic6_places.png'),
    ('topic6_recorded.png', 'topic6_recorded.png'),
    ('topic8_drift.png', 'topic8_drift.png'),
    ('topic8_blind.png', 'topic8_blind.png'),
    ('exercise_scenes.png', 'exercise_scenes.png'),
]
PHOTOS = [  # rendered scenes stay JPEG: (picture, name in the book, width)
    ('title_picture.jpg', 'hero.jpg', 1900),
    ('opening_film.jpg', 'opening_film.jpg', 1000),
    ('opening_kitchen.jpg', 'opening_kitchen.jpg', 1000),
    ('slide17_topic6_places.png', 'topic6_five.jpg', 900),
    ('slide11_topic5_wam0.jpg', 'wam0.jpg', 520),
    ('slide11_topic5_wam1.jpg', 'wam1.jpg', 520),
    ('slide11_topic5_wam2.jpg', 'wam2.jpg', 520),
    ('slide11_topic5_wam3.jpg', 'wam3.jpg', 520),
]
# (animation, number of the frame, name in the book); frame 0 shows the end of the story
FRAMES = [
    ('slide03_opening_sweep', 0, 'opening_sweep.png'),
    ('slide08_topic5_late', 0, 'topic5_late.png'),
    ('slide27_topic7_dual', 0, 'topic7_dual.png'),
    ('slide35_topic8_push', 0, 'topic8_push.png'),
    ('topic8_force', 0, 'topic8_force.png'),
    ('slide44_topic9_arena', 0, 'topic9_arena.png'),
    ('slide48_simulation_test', 0, 'end_test.png'),
]


def white(im):
    im = im.convert('RGBA')
    w = Image.new('RGBA', im.size, 'white')
    w.alpha_composite(im)
    return w.convert('RGB')


def save(im, out):
    im.quantize(200, dither=Image.Dither.NONE).save(FIG + out, optimize=True)


if do('frames'):
    for f, out in PICTURES:
        save(white(Image.open(f'{ROOT}/pictures/{P}{f}')), out)
    for f, out, w in PHOTOS:
        im = white(Image.open(f'{ROOT}/pictures/{P}{f}'))
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(FIG + out, quality=88)
    for a, k, out in FRAMES:
        im = Image.open(f'{ROOT}/animations/{P}{a}.gif')
        im.seek(k)
        save(white(im), out)
    print(len(PICTURES) + len(PHOTOS) + len(FRAMES), 'pictures')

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
    rd = lambda n: json.load(open(f'{ROOT}/D3/{P}{n}.json'))
    N, L, B, W = rd('calculations'), rd('lemon_network'), rd('pushing_repeated'), rd('webots_measurements')

    def bars(name, size, title, xl, labels, series, top, f=None, spread=None, small=None):
        """series: (label, values, colour or list of colours). spread: for each series the lowest and the highest value of all runs.
        small: text for a value between 0 and 1, which would be rounded to 0"""
        fig, ax = plt.subplots(figsize=size)
        leg = len(series) > 1
        fig.subplots_adjust(left=0.08 / size[0], right=1 - 0.08 / size[0], top=1 - 0.22 / size[1], bottom=((0.22 if xl else 0) + (0.2 if leg else 0) + (0.36 if any('\n' in q for q in labels) else 0.24)) / size[1])
        n, w = len(series), 0.8 / len(series)
        for j, (lab, v, col) in enumerate(series):
            x = [i + (j - (n - 1) / 2) * w for i in range(len(v))]
            ax.bar(x, v, w * 0.92, color=[C[c] for c in col] if len(col) > 1 else C[col], label=lab)
            for i, q in enumerate(v):
                y = q
                if spread:
                    lo, hi = spread[j][i]
                    ax.plot([x[i], x[i]], [lo, hi], color=C['i'], lw=0.8)
                    y = max(q, hi)
                ax.text(x[i], y + top * 0.015, (small if small and 0 < q < 1 else f.format(q) if f else f'{int(q + 0.5):,}'), ha='center', va='bottom', fontsize=6.8, color=C['i'], fontweight='medium')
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

    def rows(name, size, left, title, labels, values, cols, top, f='{:.0f}'):
        """horizontal bars with long labels"""
        fig, ax = plt.subplots(figsize=size)
        fig.subplots_adjust(left=left / size[0], right=1 - 0.3 / size[0], top=1 - 0.22 / size[1], bottom=0.05 / size[1])
        y = list(range(len(values)))[::-1]
        ax.barh(y, values, 0.68, color=[C[c] for c in cols])
        for a, b in zip(y, values):
            if not b:  # an empty line between two groups
                continue
            ax.text(b + top * 0.012, a, f.format(b), va='center', fontsize=6.8, color=C['i'], fontweight='medium')
        ax.set(xlim=(0, top), ylim=(-0.5, len(values) - 0.5))
        ax.set_xticks([])
        ax.set_yticks(y, labels)
        ax.tick_params(axis='y', length=0, labelcolor=C['i'])
        ax.spines['bottom'].set_visible(False)
        ax.set_title(title)
        fig.savefig(FIG + name + '.pdf')
        plt.close(fig)
        print(name)

    def lines(name, size, title, xl, yl, series, xlim, ylim, right=0.1, xt=None, yt=None, left=0.42):
        """series: (x, y, colour, style, text at the end or None, shift of the text)"""
        fig, ax = plt.subplots(figsize=size)
        fig.subplots_adjust(left=left / size[0], right=1 - right / size[0], top=1 - 0.22 / size[1], bottom=0.4 / size[1])
        for x, y, c, st, lab, dy in series:
            ax.plot(x, y, st, color=C[c], lw=1.4, ms=3, clip_on=False)
            if lab:
                ax.annotate(lab, (x[-1], y[-1]), xytext=(5, dy), textcoords='offset points', va='center', fontsize=6.8, color=C[c], fontweight='medium', annotation_clip=False)
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl, ylabel=yl)
        if xt: ax.set_xticks(*xt)
        if yt: ax.set_yticks(yt)
        ax.grid(axis='y', color=C['l'], lw=0.35)
        ax.set_axisbelow(True)
        ax.set_title(title)
        return fig, ax

    def done(fig, name):
        fig.savefig(FIG + name + '.pdf')
        plt.close(fig)
        print(name)

    # D3.5
    d = L['distance_cm']
    # the first value is the usual test: places like those of the training, spread by 1 cm. It is no point at the distance 0, so it stands beside the curve
    fig, ax = lines('chart_distance', (4.3, 2.0), 'Answers less than 2 cm beside the lemon (%)', 'Exact distance of the lemon from its usual place (cm)', '', [(d[1:], L['many']['mean'][1:], 's', '-o', 'many places', 0), (d[1:], L['one']['mean'][1:], 'a', '-o', 'one place', 0)], (-2.6, 14), (0, 105), right=0.75, left=0.3, xt=([-1.5, 1, 2, 4, 6, 8, 10, 12, 14], ['usual\ntest', '1', '2', '4', '6', '8', '10', '12', '14']))
    ax.fill_between(d[1:], L['one']['lo'][1:], L['one']['hi'][1:], color=C['a'], alpha=0.13, lw=0)
    ax.plot([-1.5], [L['many']['mean'][0]], 'o', color=C['s'], ms=4.5, clip_on=False)
    ax.plot([-1.5, -1.5], [L['one']['lo'][0], L['one']['hi'][0]], color=C['a'], alpha=0.35, lw=3, solid_capstyle='butt')
    ax.plot([-1.5], [L['one']['mean'][0]], 'o', color=C['a'], ms=4.5, clip_on=False)
    ax.axvline(-0.2, color=C['l'], lw=0.8)
    done(fig, 'chart_distance')
    c = N['chunks_example']
    fig, ax = lines('chart_chunks', (4.6, 1.75), 'Place that is sent to the arm (cm)', 'Time (s)', '', [(c['t'], c['replace'], 'a', '-', 'from the\nbeginning', 12), (c['t'], c['skip'], 't', '-', 'skips', 0), (c['t'], c['cont'], 's', '-', 'skips and\ncontinues', -13)], (0, c['t'][-1]), (min(c['replace'] + c['cont']) - 2, max(c['replace'] + c['cont']) + 2), right=0.7, left=0.3)
    done(fig, 'chart_chunks')
    st = ['1', '10', '20', '50', '100']
    bars('chart_steps', (3.3, 1.7), 'Tasks without any failure (%)', 'Steps in a row, each with 99%', st, [('', [N['steps']['0.99'][k] for k in st], 'sssaa')], 112)

    # D3.7
    bars('chart_dual', (3.0, 1.75), 'Time above the right cup (%)', '', ['only slow', 'only fast', 'both'], [('', [N['dual'][k]['mean'] for k in ('slow', 'fast', 'both')], 'tas')], 96, spread=[[(N['dual'][k]['p5'], N['dual'][k]['p95']) for k in ('slow', 'fast', 'both')]])
    q = N['dual_delay']
    x = [float(k) for k in q]
    fig, ax = lines('chart_delay', (4.0, 1.9), 'Time above the right cup (%)', 'Delay of the slow part (s)', '', [(x, [q[k][1]['mean'] for k in q], 's', '-o', 'both parts', 0), (x, [q[k][0]['mean'] for k in q], 't', '-o', 'only slow', 0)], (0, 0.8), (0, 100), right=0.65, left=0.3)
    done(fig, 'chart_delay')

    # D3.8
    E = ['30', '100', '300', '1000', '4000']
    bars('chart_learning', (3.3, 1.75), 'Error after one new push (mm)', 'Pushes in the training', ['30', '100', '300', '1,000', '4,000'], [('', [B['one_mm'][k]['mean'] for k in E], 't')], 25, '{:.1f}', spread=[[(B['one_mm'][k]['lo'], B['one_mm'][k]['hi']) for k in E]])
    F = ['1', '5', '20', '100', '600']
    S = lambda k: B['success']['look_4000' if k == '600' else 'futures_' + k]
    bars('chart_futures', (3.3, 1.75), 'Goals reached (%)', 'Pushes that are compared before each step', F, [('', [S(k)['mean'] for k in F], 't')], 108, spread=[[(S(k)['lo'], S(k)['hi']) for k in F]], small='<1')

    # D3.9
    # two groups: other hands, and averages over several tasks against single tasks. So they stand apart
    rows('chart_gemini', (3.7, 2.15), 1.45, 'Success (%), statement of the company', ['Pick up from the shelf', 'Pick up from the table', 'Pick up from the floor', '', 'Unscrew a bulb', 'Tie a bag', 'Close a zip bag', 'Screw in a bulb', 'Use a dustpan'], [76.3, 68.4, 45.7, 0, 92, 44, 40, 36, 32], 'sssstttttt', 105)
    rows('chart_robolab', (3.5, 1.35), 1.45, 'RoboLab-120, success in simulation (%)', ['silos-0', 'CamUVA-Cosmos3-Nano', 'Cosmos3-Nano-Policy', r'$\pi_{0.5}$', r'$\pi_0$'], [89.2, 66.8, 36.8, 28.0, 5.0], 'ttttt', 105)
    iv = ['1/1', '8/10', '16/20', '40/50', '80/100', '400/500']
    fig, ax = plt.subplots(figsize=(3.9, 1.65))
    fig.subplots_adjust(left=0.75 / 3.9, right=1 - 0.75 / 3.9, top=1 - 0.22 / 1.65, bottom=0.24 / 1.65)
    for i, k in enumerate(iv):
        lo, hi = [min(100, max(0, v)) for v in N['wilson'][k]]
        a, b = map(int, k.split('/'))
        y = len(iv) - 1 - i
        ax.plot([lo, hi], [y, y], color=C['t'], lw=3.2, solid_capstyle='butt')
        ax.plot([100 * a / b], [y], 'o', color=C['a'], ms=3.6, clip_on=False, zorder=5)
        ax.text(103, y, f'{lo:.0f} to {hi:.0f}%', va='center', fontsize=6.8, color=C['i'])
    ax.set(xlim=(0, 100), ylim=(-0.6, len(iv) - 0.4))
    ax.set_xticks([0, 25, 50, 75, 100], ['0%', '25%', '50%', '75%', '100%'])
    ax.set_yticks(range(len(iv)), [k.replace('/', ' of ') for k in iv[::-1]])
    ax.tick_params(axis='y', length=0, labelcolor=C['i'])
    ax.grid(axis='x', color=C['l'], lw=0.35)
    ax.spines['left'].set_visible(False)
    ax.set_title('True success rates that fit to the result (95%)')
    done(fig, 'chart_ranges')
    K = ['5', '10', '20', '50', '100']
    bars('chart_worse', (3.3, 1.7), 'The worse robot is ahead (% of the tests)', 'Tries with each robot', K, [('', [N['worse_wins'][k][0] for k in K], 'a')], 29)

    # exercise
    T = ['standard', 'moved', 'word', 'light', 'stranger', 'camera']
    m = W['delivered']['successes'] | W['matrix 20, scenes 1000']['successes']
    bars('chart_tests', (4.9, 1.95), 'Success in 20 trials (%)', '', T, [(n, [5 * m[t][j] for t in T], 'ats'[j]) for j, n in enumerate(['network A', 'network B', 'network C'])], 112)
    s4 = [W[f'stranger {k}'] for k in ('5', '10', '20', '100')]
    bars('chart_stranger', (3.6, 1.8), 'Test “stranger”: success (%)', 'Trials', ['5', '10', '20', '100'], [(n, [100 * r['successes']['stranger'][j] / r['trials'] for r in s4], 'at'[j]) for j, n in enumerate(['network A', 'network B'])], 60)
    c8 = W['close 8, 20 trials']['successes']['standard']
    bars('chart_list_close', (2.35, 1.6), 'Usual test, 8 mm (%)', '', ['A', 'B', 'C'], [('', [5 * v for v in c8], 'ats')], 115)
    bars('chart_list_all', (2.35, 1.6), 'Mean of all six tests, 15 mm (%)', '', ['A', 'B', 'C'], [('', [sum(5 * m[t][j] for t in T) / 6 for j in range(3)], 'ats')], 115)

    # Go deeper
    H, s_, d_ = 50, 25, 5
    import math

    def weight(i):
        if i < d_: return 1.0
        if i >= H - s_: return 0.0
        k = (H - s_ - i) / (H - s_ - d_ + 1)
        return k * (math.exp(k) - 1) / (math.e - 1)

    fig, ax = lines('chart_weights', (3.6, 1.65), 'Weight of the old chunk', 'Number of the movement', '', [(list(range(H)), [weight(i) for i in range(H)], 't', '-', None, 0)], (0, H), (0, 1.08), left=0.3, yt=[0, 0.5, 1])
    done(fig, 'chart_weights')
    bars('chart_smolvla', (3.9, 1.8), 'Mean of three tasks on a real arm (%), statement of the authors', '', ['SmolVLA', r'$\pi_0$', 'ACT', 'SmolVLA without\nother robots'], [('', [78.3, 61.7, 48.3, 51.7], 'tggp')], 92, '{:.1f}')
    ch = N['choose']
    print('choose', json.dumps(ch)[:300])
    h = B['hope']
    fig, axs = plt.subplots(1, 2, figsize=(4.7, 1.9), sharey=True)
    fig.subplots_adjust(left=0.05, right=0.99, top=1 - 0.22 / 1.9, bottom=0.62 / 1.9, wspace=0.08)
    for ax, k, t in zip(axs, ('30', '4000'), ('Model from 30 pushes', 'Model from 4,000 pushes')):
        for j, (lab, col) in enumerate((('predicted', 't'), ('real', 'a'))):
            v = [h[f'{k}_{u}'][j] for u in (1, 20, 600, 5000)]
            x = [i + (j - 0.5) * 0.4 for i in range(4)]
            ax.bar(x, v, 0.37, color=C[col], label=lab)
            for a, b in zip(x, v):
                ax.text(a, b + 0.25, f'{b:.1f}', ha='center', fontsize=6.2, color=C['i'])
        ax.set_xticks(range(4), ['1', '20', '600', '5,000'])
        ax.set(ylim=(0, 17.5), xlabel='Pushes that are compared')
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.set_title(t + ': cost')
    fig.legend(*axs[0].get_legend_handles_labels(), loc='lower center', bbox_to_anchor=(0.5, -0.01), ncol=2, handlelength=1, handleheight=0.9)
    done(fig, 'chart_hope')
    PR = N['pairs']
    kk = ['10', '25', '50', '100', '200', '400', '600']
    x = [math.log10(int(k)) for k in kk]
    fig, ax = lines('chart_pairs', (4.3, 1.9), 'Right in 1,000 repeats (%)', 'Pairs that were compared', '', [(x, [PR[k]['best'] for k in kk], 's', '-o', 'the best model', 4), (x, [PR[k]['all_right'] for k in kk], 't', '-o', 'the whole order', -5)], (1, x[-1]), (0, 105), right=0.95, left=0.3, xt=(x, kk))
    done(fig, 'chart_pairs')
