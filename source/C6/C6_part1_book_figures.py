"""Figures of the book chapter C6_1: first frames of the animations, still pictures, and the charts drawn again for paper.

    .venv/bin/python C6/C6_part1_book_figures.py      -> ../book/fig/C6_1/

Needs the finished animations and pictures of C6, part 1, and the numbers of C6_part1_numbers.py.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C6_1') + '/'

# (file, frame of an animation, name in the book). The first frame of these animations shows the end.
FRAMES = [
    ('pictures/C6_part1_opening_robot.png', 0, 'opening_robot'),
    ('animations/C6_part1_topic1_thinking_and_walking.gif', 0, 'topic1_thinking_and_walking'),
    ('animations/C6_part1_slide08_topic1_archi.gif', 0, 'topic1_three_robots'),
    ('animations/C6_part1_topic1_three_clocks.gif', 0, 'topic1_three_clocks'),
    ('animations/C6_part1_topic2_state_machine.gif', 0, 'topic2_state_machine'),
    ('animations/C6_part1_topic2_more_arrows.gif', 0, 'topic2_more_arrows'),
    ('animations/C6_part1_topic2_more_branches.gif', 0, 'topic2_more_branches'),
    ('animations/C6_part1_topic2_battery_guard.gif', 0, 'topic2_battery_guard'),
    ('animations/C6_part1_topic3_guest.gif', 0, 'topic3_guest'),
    ('pictures/C6_part1_topic3_half_a_period.png', 0, 'topic3_half_a_period'),
    ('animations/C6_part1_topic7_ladder.gif', 0, 'topic7_ladder'),
    ('pictures/C6_part1_topic7_thousand_orders.png', 0, 'topic7_thousand_orders'),
    ('animations/C6_part1_slide41_simulation_sim1.gif', 0, 'exercise'),
    ('pictures/C6_part1_exercise_panel_first.png', 0, 'exercise_panel_first'),
    ('pictures/C6_part1_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('pictures/C6_part1_G7_four_clocks.png', 0, 'G7_four_clocks'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- charts
N = json.load(open(ROOT + '/C6/C6_part1_numbers.json'))
J = json.load(open(ROOT + '/C6/C6_part1_chart_data.json'))
CH = json.load(open(ROOT + '/C6/C6_part1_chattering.json'))
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, P, G, INK = '#0B8A8F', '#5B4FB5', '#E4572E', '#D98E1F', '#667480', '#16202A'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.1,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.grid': True, 'axes.grid.axis': 'y', 'grid.color': '#E3E8EC', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


# delays: luck, and the three offers
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.75), gridspec_kw=dict(width_ratios=[1, 1.25], wspace=0.28))
names = ['Good luck', 'Average', 'Bad luck']
a.bar(names, [81] * 3, 0.6, color=S, label='working')
a.bar(names, [0, 180, 360], 0.6, bottom=81, color=P, label='waiting')
for i, v in enumerate((81, 261, 441)):
    a.text(i, v + 8, str(v), ha='center', weight='medium')
a.set_ylim(0, 590)
a.set_ylabel('milliseconds')
a.legend(loc='upper left', handlelength=1, borderpad=0)
off = [('Today', 'chain'), ('New\ncomputer', 'fast'), ('Faster\nmap', 'map2'), ('Woken by\nmessages', 'event')]
mean, worst = [261, 246, 211, 136], [441, 426, 341, 191]
for i in range(4):
    b.bar(i - 0.19, mean[i], 0.36, color=S, label='average' if i == 0 else None)
    b.bar(i + 0.19, worst[i], 0.36, color=A, label='longest' if i == 0 else None)
    b.text(i - 0.19, mean[i] + 8, str(mean[i]), ha='center')
    b.text(i + 0.19, worst[i] + 8, str(worst[i]), ha='center')
b.set_xticks(range(4), [o[0] for o in off])
b.set_ylim(0, 590)
b.legend(loc='upper right', handlelength=1, borderpad=0, ncols=2, columnspacing=1)
for x in (a, b):
    x.tick_params(axis='x', length=0)
save(fig, 'topic3_luck_and_offers')

# 10,000 guests
fig, a = plt.subplots(figsize=(4.4, 1.55))
bins = N['hist']['bins']
a.bar([x + 10 for x in bins], N['hist']['own'], 18, color=P, label='every program has its own clock')
a.bar([x + 10 for x in bins], N['hist']['event'], 18, color=S, alpha=0.78, label='woken by messages')
a.set_xlabel('delay until the brakes work (ms)')
a.set_ylabel('% of the guests')
a.set_xlim(60, 460)
a.legend(loc='upper right', handlelength=1)
save(fig, 'topic3_ten_thousand_guests')

# stopping distance
fig, a = plt.subplots(figsize=(3.9, 1.6))
lab = [f'{q[0]:.1f} m/s' for q in N['stop']]
a.bar(lab, [q[1] for q in N['stop']], 0.55, color=A, label='driving on during the delay')
a.bar(lab, [q[2] for q in N['stop']], 0.55, bottom=[q[1] for q in N['stop']], color=G, label='braking')
for i, q in enumerate(N['stop']):
    a.text(i, q[3] + 0.03, f'{q[3]:.2f} m', ha='center', weight='medium')
a.set_ylim(0, 2.2)
a.set_ylabel('metres')
a.tick_params(axis='x', length=0)
a.legend(loc='upper left', handlelength=1)
save(fig, 'topic3_stopping_distance')

# residual
fig, (a, b) = plt.subplots(2, 1, figsize=(4.4, 2.3), sharex=True, gridspec_kw=dict(hspace=0.18))
t = J['res']['t']
a.plot(t, J['res']['w'], color=A, label='wheels')
a.plot(t, J['res']['g'], color=T, label='gyroscope')
a.set_ylabel('rad/s')
a.legend(loc='lower left', handlelength=1.4, ncols=2)
b.plot(t, J['res']['r'], color=INK, lw=0.9)
b.axhline(0.15, color=A, lw=0.9, ls='--')
b.text(7.95, 0.18, 'limit 0.15', color=A, ha='right')
b.axvline(4.25, color=G, lw=0.7, ls=':')
b.text(4.30, 0.70, 'alarm at 4.25 s', color=INK)
b.set_ylabel('difference')
b.set_ylim(0, 0.8)
b.set_xlabel('time (s)')
b.set_xlim(0, 8)
save(fig, 'topic7_residual')

# chain of steps
fig, a = plt.subplots(figsize=(3.7, 1.5))
n = range(21)
a.plot(n, [100 * 0.99**k for k in n], color=A)
a.plot(n, [100 * 0.9999**k for k in n], color=S)
a.text(20.2, 81.3, 'no second try: 81.8', color=A, va='center')
a.text(20.2, 99.6, 'second try: 99.8', color=S, va='center')
a.set_ylim(78, 101)
a.set_xlim(0, 20)
a.set_xticks(range(0, 21, 5))
a.set_xlabel('number of steps in the job, 99% each')
a.set_ylabel('jobs that succeed, %')
save(fig, 'topic7_chain')

# G4 chattering: the first minute, and five seconds of the second run enlarged
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.6), gridspec_kw=dict(width_ratios=[1.35, 1], wspace=0.3))
m = len(CH['memory']['t'])
a.plot(CH['memory']['t'], CH['memory']['b'], color=S, label='Fallback with memory')
a.plot(CH['memory']['t'], CH['reactive']['b'][:m], color=A, ls='--', label='reactive Fallback')
a.set_ylim(0, 150)
a.set_yticks([0, 50, 100])
a.set_xlim(0, CH['memory']['t'][-1])
a.set_xlabel('time (s)')
a.set_ylabel('battery, %')
a.legend(loc='upper left', handlelength=1.8)
b.plot(CH['reactive']['zt'], CH['reactive']['zb'], color=A)
b.axhline(10, color=G, lw=0.7, ls=':')
b.set_ylim(9.8, 10.3)
b.set_yticks([9.8, 10, 10.2])
b.set_xlim(19, 23.8)
b.set_xlabel('time (s)')
b.set_title('reactive Fallback, enlarged', fontsize=7.4)
save(fig, 'G4_chattering')

# G9 CUSUM
fig, a = plt.subplots(figsize=(4.2, 1.6))
r, g = N['cusum_run']['r'], N['cusum_run']['g']
x = [i * 0.05 for i in range(len(r))]
k = [i for i, v in enumerate(x) if 2 <= v <= 7]
a.plot([x[i] for i in k], [r[i] for i in k], color=G, lw=0.8, label='residual')
a.plot([x[i] for i in k], [g[i] for i in k], color=A, label='sum')
a.axhline(0.35, color=T, lw=0.9, ls='--')
a.text(2.05, 0.38, 'limit H', color=T)
a.axvline(5, color=G, lw=0.7, ls=':')
a.text(4.95, 0.75, 'slip begins', ha='right')
a.set_ylim(-0.15, 0.95)
a.set_xlim(2, 7)
a.set_xlabel('time (s)')
a.legend(loc='upper left', handlelength=1.4, bbox_to_anchor=(0, 1.02))
save(fig, 'G9_cusum')

# G10 fleet
fig, a = plt.subplots(figsize=(3.7, 1.55))
a.plot(N['fleet']['n'], N['fleet']['w'], color=A, label='simulation')
a.plot([0, 41, 60], [0, 0, 57], color=T, ls='--', lw=0.9, label='lower limit')
a.set_xlim(0, 60)
a.set_ylim(0, 60)
a.set_xlabel('robots for one person')
a.set_ylabel('mean wait (minutes)')
a.legend(loc='upper left', handlelength=1.6)
save(fig, 'G10_fleet')
