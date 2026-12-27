"""Figures of the book chapter C2_1: single frames of the animations, still pictures of the slides, and small charts.

    .venv/bin/python C2/C2_part1_book_figures.py      -> ../book/fig/C2_1/

Needs the finished animations and pictures of C2, part 1, and C2/C2_part1_chart_data.json (from C2_part1_numbers.py).
hero.jpg, the opening picture of the chapter, is made by C2_part1_title_picture.py.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C2_1') + '/'

# ---------------------------------------------------------------- frames and pictures: (file, frame of an animation, name in the book)
FRAMES = [
    ('animations/C2_part1_topic1_by_hand.gif', 0, 'topic1_by_hand'),
    ('animations/C2_part1_topic1_three_steps.gif', 0, 'topic1_three_steps'),
    ('animations/C2_part1_slide06_topic1_state.gif', 0, 'topic1_state'),
    ('animations/C2_part1_slide07_topic1_pend.gif', 0, 'topic1_pendulums'),
    ('animations/C2_part1_slide10_topic1_coll.gif', 0, 'topic1_pairs'),
    ('animations/C2_part1_topic1_three_floors.gif', 0, 'topic1_three_floors'),
    ('animations/C2_part1_slide08_topic1_tower.gif', 0, 'topic1_tower'),
    ('animations/C2_part1_slide12_topic1_slope.gif', 0, 'topic1_ramp'),
    ('animations/C2_part1_slide13_topic1_tunnel.gif', 0, 'topic1_tunnel'),
    ('animations/C2_part1_topic1_other_floor.gif', 0, 'topic1_other_floor'),
    ('animations/C2_part1_slide26_topic4_roll.gif', 0, 'topic4_rollers'),
    ('animations/C2_part1_slide30_topic4_mist.gif', 0, 'topic4_accidents'),
    ('animations/C2_part1_slide34_simulation_ex1.gif', 0, 'exercise'),
    ('pictures/C2_part1_exercise_panel.png', 0, 'exercise_panel'),
    ('pictures/C2_part1_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('pictures/C2_part1_G2_loops.png', 0, 'G2_loops'),
    ('pictures/C2_part1_G3_cones.png', 0, 'G3_cones'),
    ('pictures/C2_part1_G4_sweep.png', 0, 'G4_sweep'),
    ('pictures/C2_part1_G4_cup.png', 0, 'G4_cup'),
    ('pictures/C2_part1_G5_two_ways.png', 0, 'G5_two_ways'),
    ('pictures/C2_part1_G10_chaos.png', 0, 'G10_chaos'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)
for a, b in (('09_topic1_go2_visc.png', 'topic1_to_look_at'), ('09_topic1_go2_colc.png', 'topic1_to_touch'), ('14_topic1_depth_ideal.jpg', 'topic1_depth_exact'), ('14_topic1_depth_real.jpg', 'topic1_depth_errors')):
    im = Image.open(f'{ROOT}/pictures/C2_part1_slide{a}')
    if im.mode == 'RGBA':
        w = Image.new('RGB', im.size, 'white')
        w.paste(im, mask=im.split()[3])
        im = w
    im.convert('RGB').save(FIG + b + '.jpg', quality=92)
    print(b, im.size)
six = [Image.open(f'{ROOT}/pictures/C2_part1_slide24_topic4_b{i}.jpg').convert('RGB') for i in range(1, 7)]
w, h = six[0].size
page = Image.new('RGB', (3 * w + 24, 2 * h + 12), 'white')
[page.paste(im.resize((w, h)), ((i % 3) * (w + 12), (i // 3) * (h + 12))) for i, im in enumerate(six)]
page.save(FIG + 'topic4_six_steps.jpg', quality=90)

# ---------------------------------------------------------------- charts
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
INK, GRY, ACT, SENSE, THINK, POW = '#16202A', '#667480', '#E4572E', '#0B8A8F', '#5E50B8', '#F0A93B'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': GRY, 'xtick.color': INK, 'ytick.color': INK, 'axes.labelcolor': INK})
D = json.load(open(ROOT + '/C2/C2_part1_chart_data.json'))


def chart(name, size, xl='', yl=''):
    fig, ax = plt.subplots(figsize=size)
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    [ax.spines[s].set_visible(False) for s in ('top', 'right')]
    ax.tick_params(length=2.5, width=0.6)

    def save():
        fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(fig)
        print(name)

    return ax, save


ax, save = chart('topic1_hard_floor', (4.4, 1.55), 'time (s)', 'height (m)')
ax.plot(D['hard']['t'], D['hard']['4'], color=ACT, lw=1.6)
ax.plot(D['hard']['t'], D['hard']['0.5'], color=SENSE, lw=1.6)
ax.text(1.30, 3.35, 'step 4 ms', color=ACT, weight='medium', ha='center')
ax.text(0.90, 1.15, 'step 0.5 ms', color=SENSE, weight='medium', ha='center')
ax.set_ylim(0, 4.1)
ax.set_xlim(0, 2.2)
save()

ax, save = chart('topic1_computing_time', (4.4, 1.05))
for y, a, b in ((1, 15, 35), (0, 31, 59)):  # the numbers of the slide; a new measurement (C2_part1_numbers.py time) differs by about 1 percent
    x = 0
    for v, col, tc in ((a, POW, INK), (b, ACT, 'white'), (100 - a - b, '#B4BEC7', INK)):
        ax.barh(y, v, 0.62, left=x, color=col)
        ax.text(x + v / 2, y, f'{v}%', ha='center', va='center', color=tc, weight='medium')
        x += v
ax.set_yticks([1, 0], ['Robot dog, 4 contacts', 'Bowl, 198 contacts'])
ax.set_xticks([])
ax.set_xlim(0, 100)
[ax.text(x, 1.52, t, color=c, weight='medium') for x, t, c in ((0, 'finding contacts', '#B87400'), (27, 'contact forces', ACT), (75, 'everything else', GRY))]
ax.spines['bottom'].set_visible(False)
save()

ax, save = chart('G1_limit', (3.6, 1.45), 'damping ratio ζ', 'largest stable h ω')
ax.plot(D['limit']['zeta'], D['limit']['formula'], color=THINK, lw=1.6)
ax.plot(D['limit']['zeta'], D['limit']['num'], 'o', color=ACT, ms=2.6)
ax.set_ylim(0, 2.1)
ax.set_xlim(0, 1.5)
save()

ax, save = chart('G7_depth', (3.6, 1.45), 'distance (m)', 'error of the depth (mm)')
ax.plot(D['depth']['z'], D['depth']['s'], color=ACT, lw=1.6)
ax.set_xlim(0, 4)
ax.set_ylim(0, 60)
save()

ax, save = chart('G8_motor', (4.4, 1.7), 'time (s)', 'angle (rad)')
for k, col, t in (('ideal', GRY, 'ideal motor'), ('limit', SENSE, '+ limits of torque and speed'), ('rotor', THINK, '+ rotor behind the gear'), ('all', ACT, '+ friction and 20 ms delay')):
    ax.plot(D['motor']['t'], D['motor'][k], color=col, lw=1.4, label=t)
ax.set_xlim(0, 0.6)
ax.set_ylim(0, 1.25)
ax.legend(frameon=False, loc='lower right', handlelength=1.4)
save()

ax, save = chart('G9_eight_programs', (3.4, 1.5), 'program', 'success (%)')
for i, (k, col, t) in enumerate((('real', INK, '“real” world, μ = 0.60'), ('good', SENSE, 'simulator A, μ = 0.80'), ('bad', ACT, 'simulator B, μ = 0.25'))):
    ax.bar([j + 1 + (i - 1) * 0.27 for j in range(8)], [100 * q for q in D['gap'][k]], 0.25, color=col, label=t)
ax.set_xticks(range(1, 9))
ax.set_ylim(0, 105)
ax.legend(frameon=False, loc='upper left', handlelength=1.0, bbox_to_anchor=(1.0, 1.05))
save()
