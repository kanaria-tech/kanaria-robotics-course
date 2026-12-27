"""Figures of the book chapter C2_2: single frames of the animations, still pictures of the slides, and small charts.

    .venv/bin/python C2/C2_part2_book_figures.py      -> ../book/fig/C2_2/

Needs the finished animations and pictures of C2, part 2, and the results C2_part2_chart_data.json, C2_part2_main_numbers.json,
C2_part2_deeper_numbers.json and C2_part2_cup_finder_results.json.
hero.jpg, the opening picture of the chapter, is made by C2_part2_title_picture_and_animations_3d.py.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C2_2') + '/'

# ---------------------------------------------------------------- frames and pictures: (file, frame of an animation as a share of its length, name)
FRAMES = [
    ('animations/C2_part2_topic3_search.gif', 0, 'topic3_search'),
    ('animations/C2_part2_topic3_two.gif', 0, 'topic3_two_worlds'),
    ('animations/C2_part2_topic3_old_news.gif', 0, 'topic3_old_place'),
    ('animations/C2_part2_topic3_push.gif', 0, 'topic3_push'),
    ('animations/C2_part2_topic3_fit.gif', 0, 'topic3_fit'),
    ('animations/C2_part2_topic3_many.gif', 0, 'topic3_many_worlds'),
    ('animations/C2_part2_topic3_adapt.gif', 0, 'topic3_feel'),
    ('animations/C2_part2_topic6_hil.gif', 0.17, 'topic6_test_bench'),
    ('animations/C2_part2_topic6_two_robots.gif', 0.55, 'topic6_two_robots'),
    ('animations/C2_part2_slide28_topic6_wear.gif', 0, 'topic6_wear'),
    ('animations/C2_part2_slide31_topic6_rt.gif', 0, 'topic6_real_time'),
    ('animations/C2_part2_slide33_simulation_ex2.gif', 0, 'exercise'),
    ('pictures/C2_part2_exercise_panel.png', 0, 'exercise_panel'),
    ('pictures/C2_part2_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('pictures/C2_part2_topic3_other_movement.png', 0, 'topic3_other_movement'),
    ('pictures/C2_part2_topic5_photos.png', 0, 'topic5_photos'),
    ('pictures/C2_part2_topic5_rooms.png', 0, 'topic5_rooms'),
    ('pictures/C2_part2_G11_clouds.png', 0, 'G11_clouds'),
    ('pictures/C2_part2_G12_movements.png', 0, 'G12_movements'),
    ('pictures/C2_part2_G14_residuals.png', 0, 'G14_residuals'),
    ('pictures/C2_part2_G15_late_brake.png', 0, 'G15_late_brake'),
    ('pictures/C2_part2_G17_ranges.png', 0, 'G17_ranges'),
    ('pictures/C2_part2_G18_mass.png', 0, 'G18_mass'),
    ('pictures/C2_part2_G19_intervals.png', 0, 'G19_intervals'),
    ('pictures/C2_part2_G21_alarm.png', 0, 'G21_alarm'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(int(k * im.n_frames))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)
P = lambda n: Image.open(f'{ROOT}/pictures/{n}').convert('RGB')
P('C2_part2_topic5_found.jpg').save(FIG + 'topic5_found.jpg', quality=92)
P('C2_part2_slide20_topic5_grid.jpg').save(FIG + 'topic5_random_worlds.jpg', quality=90)
four = [P(f'C2_part2_slide19_topic5_lab{i}.jpg') for i in range(1, 5)]
w, h = four[0].size
page = Image.new('RGB', (4 * w + 36, h), 'white')
[page.paste(im, (i * (w + 12), 0)) for i, im in enumerate(four)]
page.resize((page.size[0] * 2 // 3, page.size[1] * 2 // 3), Image.LANCZOS).save(FIG + 'topic5_four_answers.jpg', quality=90)
for i, n in enumerate(('clean', 'varied', 'stand_ins')):
    P(f'C2_part2_slide21_topic5_k{i + 1}.jpg').save(FIG + f'topic5_{n}.jpg', quality=90)

# ---------------------------------------------------------------- charts
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
INK, GRY, ACT, SENSE, THINK, POW = '#16202A', '#667480', '#E4572E', '#0B8A8F', '#5E50B8', '#F0A93B'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': GRY, 'xtick.color': INK, 'ytick.color': INK, 'axes.labelcolor': INK})
read = lambda n: json.load(open(f'{ROOT}/C2/C2_part2_{n}.json'))
D, M, Q, CUP = read('chart_data'), read('main_numbers'), read('deeper_numbers'), read('cup_finder_results')


def chart(name, size, n=1):
    fig, ax = plt.subplots(1, n, figsize=size)
    for a in ax if n > 1 else [ax]:
        [a.spines[s].set_visible(False) for s in ('top', 'right')]
        a.tick_params(length=2.5, width=0.6)

    def save():
        fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
        plt.close(fig)
        print(name)

    return ax, save


def bars(name, size, labels, values, colors, text, hi):
    ax, save = chart(name, size)
    y = range(len(labels))[::-1]
    ax.barh(y, values, 0.62, color=colors)
    [ax.text(v + hi * 0.012, i, text(v), va='center', weight='medium') for i, v in zip(y, values)]
    ax.set_yticks(list(y), labels)
    ax.set_xticks([])
    ax.set_xlim(0, hi)
    ax.spines['bottom'].set_visible(False)
    return ax, save


s = D['sens']
ax, save = bars('topic3_sensitivity', (4.4, 1.35), ['50 ms more delay', '50% more mass', 'half the friction', 'motor 15% weaker', 'right values'], [s['Delay 50 ms longer'], s['Heavier: +50% mass'], s['Friction half as large'], s['Motor 15% weaker'], 3.7], [ACT, ACT, GRY, GRY, SENSE], lambda v: f'{v:.0f} cm', 55)
ax.plot([15, 15], [-0.5, 4.5], color=INK, lw=0.9, ls='--')
ax.text(15.6, -0.05, 'shelf', color=INK, va='center')
save()

ax, save = chart('topic3_variety', (4.7, 1.45), 2)
V = [v for v in D['variety'] if v[0] <= 4]
ax[0].plot([v[0] for v in V], [v[1] for v in V], color=SENSE, lw=1.6)
ax[1].plot([v[0] for v in V[1:]], [v[2] for v in V[1:]], color=ACT, lw=1.6)
ax[0].set_ylabel('parcels that arrive (%)')
ax[1].set_ylabel('time to the goal (s)')
ax[0].set_ylim(0, 105)
ax[1].set_ylim(0, 5)
[(a.set_xlabel('variety of the practice worlds'), a.set_xlim(0, 4), a.set_xticks(range(5))) for a in ax]
plt.subplots_adjust(wspace=0.32)
save()

ax, save = chart('topic3_luck', (4.4, 1.35))
for k, (e, col, t) in enumerate((('4', THINK, 'only the mass varied'), ('5', SENSE, 'measured and varied'))):
    v = [100 * x / 200 for x in M[f'200 start numbers, experiment {e}']['delivered']]
    ax.bar([i + (k - 0.5) * 0.36 for i in range(7)], v, 0.34, color=col, label=t)
    [ax.text(i + (k - 0.5) * 0.36, x + 1, f'{int(x + 0.5)}%', ha='center') for i, x in enumerate(v) if x >= 0.5]
ax.set_xlim(1.4, 6.6)
ax.set_ylim(0, 60)
ax.set_yticks([])
ax.spines['left'].set_visible(False)
ax.set_xlabel('parcels that arrive, of 6')
ax.legend(frameon=False, loc='upper left', handlelength=1.0)
save()

ax, save = chart('G13_mass', (3.6, 1.45))
I = Q['identifiable']
ax.plot(I['masses'], I['error'], color=GRY, lw=1.6)
ax.plot(I['masses'], I['error_with_plate'], color=SENSE, lw=1.6)
ax.text(4.95, 0.044, 'one recording', color=GRY, ha='right', weight='medium')
ax.text(3.35, 0.158, 'with a known load', color=SENSE, ha='right', weight='medium')
ax.set_xlabel('assumed mass of the empty cart (kg)')
ax.set_ylabel('remaining error (m/s)')
ax.set_ylim(0, 0.19)
save()

ax, save = chart('G15_sobol', (3.6, 1.35))
for k, (e, col, t) in enumerate((('first', SENSE, 'first order'), ('total', THINK, 'total'))):
    v = [Q['sensitivity'][e][i] for i in (2, 0, 1, 3)]
    ax.bar([i + (k - 0.5) * 0.36 for i in range(4)], v, 0.34, color=col, label=t)
    [ax.text(i + (k - 0.5) * 0.36, x + 0.015, f'{x:.2f}', ha='center') for i, x in enumerate(v)]
ax.set_xticks(range(4), ['delay', 'mass', 'friction', 'strength'])
ax.set_yticks([])
ax.spines['left'].set_visible(False)
ax.set_ylim(0, 0.9)
ax.legend(frameon=False, loc='upper right', handlelength=1.0)
save()

ax, save = chart('G16_winner', (4.0, 1.5))
W = Q['winner too good']
ax.plot([w[0] for w in W], [w[1] for w in W], 'o-', color=SENSE, lw=1.4, ms=3)
ax.plot([w[0] for w in W], [w[2] for w in W], 'o-', color=ACT, lw=1.4, ms=3)
ax.plot([W[0][0], W[-1][0]], [Q['best pair of the 1,000']] * 2, color=GRY, lw=1, ls='--')
ax.text(500, 1.52, 'best pair of all', color=GRY, ha='right', weight='medium')
ax.set_xscale('log')
ax.set_xticks([w[0] for w in W], [f'{int(w[0])}' for w in W])
ax.minorticks_off()
ax.text(2.4, 2.55, 'in 4,000 other worlds', color=ACT, weight='medium')
ax.text(2.4, 0.62, 'in the practice worlds', color=SENSE, weight='medium')
ax.set_ylim(0, 4)
ax.set_xlabel('number of practice worlds')
ax.set_ylabel('average time (s)')
save()

R = CUP['median of the runs']
K = [('all kinds', 'random'), ('no other objects', 'without things'), ('no patterns', 'without surfaces'), ('no varied light', 'without light'), ('fixed camera', 'without camera'), ('no noise, no blur', 'without sensor')]
ax, save = bars('G20_variety', (4.0, 1.5), [k[0] for k in K], [R[k[1]]['real'][0] for k in K], [SENSE] + [THINK] * 5, lambda v: f'{v:.1f} cm', 30)
save()
