"""Figures of the book chapter E2: single frames of the animations, still pictures, and the charts drawn again for paper.

    .venv/bin/python E2/E2_book_figures.py      -> ../book/fig/E2/

Needs the finished animations and pictures of E2 and the numbers of E2_numbers.py.
"""
import json
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'E2') + '/'

# (file, frame of an animation, name in the book). The first frame of most animations shows an important state.
FRAMES = [
    ('animations/E2_slide03_opening_two.gif', 0, 'opening_two_corridors'),
    ('pictures/E2_slide06_topic1_hall.png', 0, 'topic1_four_zones'),
    ('animations/E2_slide08_topic1_legible.gif', 0, 'topic1_two_ways'),
    ('pictures/E2_topic2_discomfort.png', 0, 'topic2_discomfort'),
    ('pictures/E2_topic2_lanes_result.png', 0, 'topic2_four_corridors'),
    ('animations/E2_slide16_topic2_predict.gif', 0, 'topic2_now_and_later'),
    ('animations/E2_topic2_freeze.gif', 0, 'topic2_freezing'),
    ('animations/E2_topic2_people_react.gif', 0, 'topic2_people_react'),
    ('pictures/E2_slide20_topic2_six.png', 0, 'topic2_six_situations'),
    ('animations/E2_slide28_topic3_point.gif', 0, 'topic3_finger_and_words'),
    ('animations/E2_slide33_topic4_blend.gif', 0, 'topic4_door'),
    ('animations/E2_slide35_topic4_delay.gif', 0, 'topic4_delay'),
    ('pictures/E2_topic5_arm_seven.png', 0, 'topic5_arm_on_a_wheelchair'),
    ('animations/E2_slide41_topic5_rehab.gif', 0, 'topic5_training'),
    ('pictures/E2_topic6_pairs.png', 0, 'topic6_twelve_people'),
    ('animations/E2_slide52_topic6_perm.gif', 0, 'topic6_coins'),
    ('animations/E2_simulation_two_carts.gif', 0, 'exercise'),
    ('pictures/E2_exercise_panel_first.png', 0, 'exercise_panel_first'),
    ('pictures/E2_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('animations/E2_slide17_topic2_vo.gif', 0, 'G3_forbidden_speeds'),
    ('animations/E2_slide25_topic3_wer.gif', 0, 'G6_table_of_mistakes'),
    ('animations/E2_slide37_topic4_wall.gif', 0, 'G11_wall'),
]
CROP = {'topic3_finger_and_words': (110, 40, 1220, 760), 'G6_table_of_mistakes': (10, 20, 1230, 825)}  # empty margins
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(k)
    if im.mode == 'RGBA':  # transparent pictures stand on white paper
        im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im)
    im = im.convert('RGB')
    if name in CROP:
        im = im.crop(CROP[name])
    if name == 'exercise':  # the film is small: twice the size for paper
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im.save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- charts
N = json.load(open(ROOT + '/E2/E2_numbers_d.json'))
C = json.load(open(ROOT + '/E2/E2_numbers_c.json'))
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
S, T, A, P, G, K, INK = '#0B8A8F', '#5B4FB5', '#E4572E', '#D98E1F', '#667480', '#2E9E5B', '#16202A'
plt.rcParams.update({
    'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': G, 'text.color': INK,
    'axes.labelcolor': G, 'xtick.color': G, 'ytick.color': G, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'lines.linewidth': 1.2,
    'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'axes.grid': True, 'axes.grid.axis': 'y', 'grid.color': '#E3E8EC', 'grid.linewidth': 0.5, 'axes.axisbelow': True,
})


def save(fig, name):
    fig.savefig(FIG + name + '.pdf', bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)
    print(name)


# trust after each ride
fig, a = plt.subplots(figsize=(4.4, 1.6))
q = N['trust']
r = range(len(q['early']))
a.plot(r, q['none'], color=G, ls=':')
a.plot(r, q['early'], color=A)
a.plot(r, q['late'], color=T, ls='--')
a.text(12, 97, 'no failure', color=G, ha='left')
a.text(5.6, 36, 'failure in ride 2', color=A)
a.text(20.6, 71.5, 'failure in ride 20', color=T, va='top')
a.set_ylim(0, 105); a.set_xlim(0, 30); a.set_xlabel('ride'); a.set_ylabel('trust (%)')
save(fig, 'topic1_trust')

# hearing at a distance, and asking or guessing
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.7), gridspec_kw=dict(wspace=0.28))
a.plot(N['snr']['r'], N['snr']['level'], color=S)
a.axhline(55, color=A, ls='--')
a.plot([1.78], [55], 'o', color=INK, ms=3)
a.text(2.0, 56.2, 'as loud as the noise: 1.8 m', color=INK)
a.text(6.4, 44.6, 'voice', color=S); a.text(6.2, 52.2, 'noise', color=A)
a.set_xlim(0, 8); a.set_ylim(38, 68); a.set_xlabel('distance to the person (m)'); a.set_ylabel('sound pressure level (dB)')
p = [50, 100]
b.plot(p, [30, 0], color=A)
b.plot(p, [5, 5], color=S, ls='--')
b.plot([91.67], [5], 'o', color=INK, ms=3)
b.text(66, 23, 'guess', color=A); b.text(52, 6.2, 'ask', color=S); b.text(90, 6.6, '92%', color=INK, ha='left')
b.set_xlim(50, 100); b.set_ylim(0, 31); b.set_xlabel('how sure is the robot? (%)'); b.set_ylabel('lost time (s)')
save(fig, 'topic3_hearing_and_asking')

# share of the computer; one helper
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.6), gridspec_kw=dict(wspace=0.28))
hits = [int(v + 0.5) for v in C['blend']['hits']]
x = [0, 20, 40, 60, 80, 100]
a.bar(x, hits, 13, color=A)
for u, v in zip(x, hits):
    a.text(u, v + 2, str(v), ha='center')
a.set_xticks(x); a.set_ylim(0, 100); a.set_xlabel('share of the computer (%)'); a.set_ylabel('runs that hit the frame (%)')
ns = ['1', '2', '3', '4', '5', '6', '8', '10', '12']
w = [N['helper'][n]['working'] for n in ns]
b.bar(ns, w, 0.62, color=S)
for i, v in enumerate(w):
    b.text(i, (v if v < 3.7 else 4) + 0.08, f'{v:.1f}', ha='center')
b.axhline(4, color=A, ls='--')
b.set_ylim(0, 5); b.set_xlabel('carts for one helper'); b.set_ylabel('working carts')
for z in (a, b):
    z.tick_params(axis='x', length=0)
save(fig, 'topic4_help_and_helper')

# power
fig, a = plt.subplots(figsize=(4.4, 1.7))
n = N['people']['curve n']
for k, c, ls, t, pos in (('0.8', K, '-', 'large difference', (24.5, 88)), ('0.5', T, '--', 'medium', (24.5, 57)), ('0.2', A, ':', 'small', (45, 18))):
    a.plot(n, N['people']['curve'][k], color=c, ls=ls)
    a.text(*pos, t, color=c)
a.axhline(80, color=G, lw=0.6)
a.set_xlim(0, 64); a.set_ylim(0, 104); a.set_xticks(range(0, 65, 8))
a.set_xlabel('number of people (everybody tries both)'); a.set_ylabel('studies that find it (%)')
save(fig, 'topic6_how_many_people')

# G1 and G2
fig, (a, b) = plt.subplots(1, 2, figsize=(4.9, 1.7), gridspec_kw=dict(wspace=0.28))
q = N['bell_curve']
for k, c, ls, t, pos in (('behind', G, ':', 'behind', None), ('0', T, '-.', 'in front, standing', None), ('0.7', S, '--', 'in front, 0.7 m/s', None), ('1.4', A, '-', 'in front, 1.4 m/s', None)):
    a.plot(q['x'], q[k], color=c, ls=ls, label=t)
a.legend(loc='upper right', fontsize=6.4, handlelength=1.8, borderpad=0, labelspacing=0.25)
a.set_xlim(0, 3); a.set_ylim(0, 1.05); a.set_xlabel('distance from the person (m)'); a.set_ylabel('cost')
q = N['observer']
u = [100 * v for v in q['part']]
b.plot(u, q['shortest'], color=G, ls='--'); b.plot(u, q['readable'], color=S)
b.text(47, 72, 'shortest way', color=G); b.text(2, 96, 'readable way', color=S)
b.set_xlim(0, 100); b.set_ylim(50, 101); b.set_xlabel('part of the way (%)'); b.set_ylabel('sure about shelf B (%)')
save(fig, 'G1_G2_bell_and_observer')

# G8: the 19 scores
fig, a = plt.subplots(figsize=(4.4, 1.5))
sc = N['conformal']['scores']
a.bar(range(1, 20), sc, 0.62, color=[A if i == 17 else S for i in range(19)])
a.axhline(sc[17], color=A, ls='--', lw=0.8)
a.text(1, sc[17] + 0.03, 'border: the 18th of 19 scores, 0.67', color=A)
a.set_xticks(range(1, 20)); a.set_ylim(0, 0.9); a.set_xlabel('rank'); a.set_ylabel('score'); a.tick_params(axis='x', length=0)
save(fig, 'G8_scores')

# G13: false alarms with many looks; interval
fig, a = plt.subplots(figsize=(4.4, 0.95))
q = N['twelve']
a.plot(q['interval'], [1, 1], color=S, lw=5, solid_capstyle='butt')
a.plot([q['mean']], [1], 'o', color=T, ms=5)
a.axvline(0, color=G, ls='--', lw=0.8)
a.text(-0.03, 1.32, 'no difference', color=G, ha='right')
a.text(q['mean'], 1.32, f"mean {q['mean']}, 95% interval {q['interval'][0]} to {q['interval'][1]}", ha='center')
a.set_yticks([]); a.spines['left'].set_visible(False); a.set_ylim(0.6, 1.6); a.set_xlim(-0.6, 2); a.grid(False)
a.set_xlabel('points in favour of the early arrow')
save(fig, 'G13_interval')
