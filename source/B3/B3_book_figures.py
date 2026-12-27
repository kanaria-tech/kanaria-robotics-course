"""Figures of the book chapter B3: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python B3/B3_book_figures.py [frames] [charts]      -> ../book/fig/B3/

hero.jpg (the opening picture) is made by B3_hand_and_key.py title.
Needs the finished animations and pictures of B3, B3_numbers.json and B3_webots_results.json."""

import json
import math
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'B3') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
# (file, frame of an animation (-1: the last one), name in the book)
FRAMES = [
    ('pictures/B3_opening_three_feelings.png', 0, 'three_feelings.png'),
    ('pictures/B3_exercise_scene.jpg', 0, 'scene.jpg'),
    ('pictures/B3_topic1_free_or_touch.png', 0, 'free_or_touch.png'),
    ('animations/B3_topic1_four_states.gif', 14, 'four_states.png'),
    ('pictures/B3_topic1_cone_answer.png', 0, 'cone.png'),
    ('pictures/B3_topic1_soft_hand.png', 0, 'soft_hand.png'),
    ('animations/B3_topic1_stick_slip.gif', 30, 'stick_slip.png'),
    ('pictures/B3_topic1_first_touch.png', 0, 'first_touch.png'),
    ('pictures/B3_topic1_ruler.png', 0, 'ruler.png'),
    ('animations/B3_topic1_three_touches.gif', -1, 'three_touches.png'),
    ('pictures/B3_topic1_events.png', 0, 'events.png'),
    ('animations/B3_topic2_key_to_edge.gif', 56, 'key_to_edge.png'),
    ('pictures/B3_topic2_which_way_answer.png', 0, 'which_way.png'),
    ('pictures/B3_topic2_votes.png', 0, 'votes.png'),
    ('animations/B3_topic2_same_push.gif', -1, 'same_push.png'),
    ('animations/B3_topic2_two_fingers.gif', -1, 'two_fingers.png'),
    ('animations/B3_topic2_closing_fingers.gif', 14, 'closing_fingers.png'),
    ('pictures/B3_topic3_turning_force.png', 0, 'turning_force.png'),
    ('animations/B3_topic3_edge_first.gif', 0, 'edge_first.png'),
    ('pictures/B3_topic3_three_signs.png', 0, 'three_signs.png'),
    ('pictures/B3_topic3_alarms.png', 0, 'alarms.png'),
    ('pictures/B3_topic4_drawer_question.png', 0, 'drawer_question.png'),
    ('pictures/B3_topic4_drawer_forces.png', 0, 'drawer_forces.png'),
    ('pictures/B3_topic4_two_contacts.png', 0, 'two_contacts.png'),
    ('pictures/B3_topic4_jammed_or_wedged.png', 0, 'jammed_or_wedged.png'),
    ('animations/B3_topic4_soft_point.gif', -1, 'soft_point.png'),
    ('pictures/B3_topic5_dots.png', 0, 'dots.png'),
    ('pictures/B3_topic5_rounded_edge.png', 0, 'rounded_edge.png'),
    ('animations/B3_topic5_spiral.gif', -1, 'spiral.png'),
    ('pictures/B3_topic5_over_the_hole.png', 0, 'over_the_hole.png'),
    ('pictures/B3_topic5_story.png', 0, 'story.png'),
    ('animations/B3_topic6_release.gif', 30, 'release.png'),
    ('pictures/B3_topic6_states.png', 0, 'states.png'),
    ('pictures/B3_G1_modes.png', 0, 'G1_modes.png'),
    ('pictures/B3_G3_stick_slip.png', 0, 'G3_stick_slip.png'),
    ('pictures/B3_G4_smaller_circle.png', 0, 'G4_smaller_circle.png'),
    ('pictures/B3_G6_limit_curves.png', 0, 'G6_limit_curves.png'),
    ('pictures/B3_G8_two_points.png', 0, 'G8_two_points.png'),
    ('pictures/B3_G10_rings.png', 0, 'G10_rings.png'),
    ('pictures/B3_G13_jamming_diagram.png', 0, 'G13_jamming.png'),
    ('pictures/B3_G16_corner.png', 0, 'G16_corner.png'),
    ('pictures/B3_G19_support.png', 0, 'G19_support.png'),
    ('animations/B3_G21_pencil.gif', 16, 'G21_pencil.png'),
]


def white(im):
    if im.mode in ('RGBA', 'P'):
        im = im.convert('RGBA')
        w = Image.new('RGBA', im.size, 'white')
        w.alpha_composite(im)
        im = w
    return im.convert('RGB')


def save(im, out):
    if out.endswith('.jpg'):
        im.save(FIG + out, quality=90)
    else:
        im.quantize(160, dither=Image.Dither.NONE).save(FIG + out, optimize=True)


def frame_of(src, frame):
    im = Image.open(os.path.join(ROOT, src))
    im.seek(im.n_frames - 1 if frame < 0 else frame)
    return white(im)


if do('frames'):
    for src, frame, out in FRAMES:
        save(frame_of(src, frame), out)
    a, b = (frame_of('animations/B3_topic2_wall.gif', k) for k in (14, 0))  # before and after, one below the other
    s = Image.new('RGB', (a.width, 2 * a.height + 24), 'white')
    s.paste(a, (0, 0))
    s.paste(b, (0, a.height + 24))
    save(s, 'wall.png')
    w = [frame_of(f'pictures/B3_exercise_wrist_{n}.jpg', 0) for n in ('stiff', 'hand', 'tip')]
    s = Image.new('RGB', (sum(q.width for q in w) + 40, w[0].height), 'white')
    x = 0
    for q in w:
        s.paste(q, (x, 0))
        x += q.width + 20
    save(s, 'three_wrists.jpg')
    a, b = frame_of('pictures/B3_exercise_scene.jpg', 0), frame_of('pictures/B3_exercise_panel_map.png', 0)  # the exercise: scene and panel
    b = b.resize((round(b.width * a.height / b.height), a.height), Image.LANCZOS) if b.height > a.height else b
    s = Image.new('RGB', (a.width + b.width + 24, a.height), 'white')
    s.paste(a, (0, 0))
    s.paste(b, (a.width + 24, (a.height - b.height) // 2))
    save(s, 'exercise.jpg')
    print(len(FRAMES) + 3, 'pictures')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B8C2')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })
    N = json.load(open(ROOT + '/B3/B3_numbers.json'))
    R = json.load(open(ROOT + '/B3/B3_webots_results.json'))
    inside = lambda k: [r[0] for r in R[k]]
    mean = lambda k, i=0: sum(r[i] for r in R[k]) / len(R[k])

    def axes(ax, title, xl):
        ax.set_title(title)
        ax.set_xlabel(xl)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)

    def figure(w, h, n=1, bottom=0.42, gap=0.42):
        f, ax = plt.subplots(1, n, figsize=(w, h), squeeze=False)
        f.subplots_adjust(left=0.32 / w, right=1 - 0.1 / w, top=1 - 0.22 / h, bottom=bottom / h, wspace=gap * n / w)
        return f, ax[0]

    def end(f, name):
        f.savefig(FIG + name + '.pdf')
        plt.close(f)
        print(name)

    # 300 pushes
    f, (ax,) = figure(4.0, 1.9)
    n = [0] * 11
    for q in N['push 60 mm all']:
        n[int((q - 20) // 5)] += 1
    ax.bar([22.5 + 5 * i for i in range(len(n))], n, width=4.5, color=C['a'])
    axes(ax, 'Number of blocks, of 300', 'Angle after the push (degrees)')
    ax.set_xticks(range(20, 76, 10))
    end(f, 'chart_pushes')

    # three values of the search: pins in, mean and range of ten sets
    f, axs = figure(5.3, 2.0, 3, gap=0.3)
    sets = [('Distance of the lines (mm)', 'line', [0.5, 1.0, 1.5, 2.0, 2.5, 3, 4], 1.5), ('Speed (mm/s)', 'speed', [10, 20, 40, 60, 80, 120], 20),
            ('Pressing force (N)', 'press', [2, 3, 5, 10, 20, 35, 50], 10)]
    for ax, (xl, k, xs, base) in zip(axs, sets):
        names = ['spiral' if x == base else (f'{k} {x}' if f'{k} {x}' in R else f'{k} {float(x)}') for x in xs]
        v = [inside(q) for q in names]
        ax.fill_between(xs, [min(q) for q in v], [max(q) for q in v], color=C['a'], alpha=0.16, lw=0)
        ax.plot(xs, [mean(q) for q in names], color=C['a'], marker='o', ms=2.4)
        axes(ax, 'Pins in, of 20' if k == 'line' else '', xl)
        ax.set(ylim=(0, 20.6), xlim=(0, max(xs) * 1.05))
        ax.set_yticks(range(0, 21, 5))
    end(f, 'chart_search')

    # stiffness: pins and side force
    f, axs = figure(4.6, 1.9, 2, gap=0.34)
    ks = ['stiffness 500', 'stiffness 1000', 'stiffness 2000', 'spiral', 'stiffness 10000', 'stiffness 20000']
    for ax, i, t, col in ((axs[0], 0, 'Pins in, of 20', 'a'), (axs[1], 5, 'Largest force sideways (N)', 'g')):
        v = [mean(k, i) for k in ks]
        ax.bar(range(6), v, color=C[col], width=0.7)
        for j, y in enumerate(v):
            ax.text(j, y + max(v) * 0.02, f'{y:.1f}' if i == 0 else f'{y:.0f}', ha='center', color=C['i'], fontsize=6.4)
        axes(ax, t, 'Stiffness (1,000 N/m)')
        ax.set_xticks(range(6), ['0.5', '1', '2', '5', '10', '20'])
        ax.set_ylim(0, max(v) * 1.12)
    end(f, 'chart_stiffness')

    # depth of the second contact
    f, (ax,) = figure(3.6, 1.9)
    r, RR, rho = 10, 10.3, 1.0
    deg = [0.9 + 0.05 * i for i in range(105)]

    def depth(q, big=RR):
        a = math.radians(q)
        x = -big + rho + (r - rho) * math.cos(a) - rho * math.sin(a)
        return ((big - x) * math.cos(a) - r) / math.sin(a)

    ax.plot(deg, [depth(q) for q in deg], color=C['t'], label='calculated')
    ax.plot(range(2, 7), [20.08, 13.38, 10.19, 8.33, 7.07], 'o', color=C['a'], ms=3.4, label='simulation in Webots')     # at 1 degree the pin reaches the bottom first
    ax.axhline(30, color=C['g'], lw=0.7, ls='--')
    ax.text(6.1, 31, 'bottom of the hole', ha='right', color=C['g'])
    axes(ax, 'Depth of the second contact (mm)', 'Tilt of the pin (degrees)')
    ax.set(ylim=(0, 40), xlim=(0, 6.3))
    ax.legend(loc='upper right', bbox_to_anchor=(1, 0.72))
    end(f, 'chart_depth')

    # is there a hole at all?
    f, (ax,) = figure(3.4, 1.8)
    v = [95.0, 79.2, 43.2, 13.2, 3.0]
    ax.bar(range(5), v, color=C['t'], width=0.68)
    for j, y in enumerate(v):
        ax.text(j, y + 2, f'{y:.0f}', ha='center', color=C['i'])
    axes(ax, 'Chance that there is a hole at all, in percent', 'Number of failed searches')
    ax.set_ylim(0, 110)
    end(f, 'chart_belief')

    # Go deeper
    f, (ax,) = figure(3.6, 1.8)
    d = [100, 120, 150, 200, 300, 400]
    ax.plot(d, [100 * N['G9 stable share'][str(q)] for q in d], color=C['t'], marker='o', ms=2.6)
    axes(ax, 'Blocks that stay at both fingers, in percent', 'Turning point: distance from the middle of the two fingers (mm)')
    ax.set(xlim=(60, 410), ylim=(0, 104))
    end(f, 'chart_G9')
    f, axs = figure(5.0, 1.9, 2, gap=0.42)
    t = [0.1 * i for i in range(81)]
    for m, col, lab in ((0.838, 'k', 'camera 2 mm'), (3.351, 'a', 'camera 4 mm')):
        axs[0].plot(t, [100 * (1 - math.exp(-q / m)) for q in t], color=C[col], label=lab)
    axes(axs[0], 'Chance that the hole is found, in percent', 'Time of the search (s)')
    axs[0].set(xlim=(0, 8), ylim=(0, 103))
    axs[0].legend(loc='lower right')
    v = [10, 20, 40, 60, 80, 120]
    axs[1].plot(v, [N[f'over the hole {q}'][1] for q in v], color=C['a'], marker='o', ms=2.6)
    axes(axs[1], 'How far the pin sinks over the hole (mm)', 'Speed of the search (mm/s)')
    axs[1].set(xlim=(0, 125), ylim=(0, 16.5))
    end(f, 'chart_G17')
