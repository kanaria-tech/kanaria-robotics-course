"""Figures of the book chapter C1_1: single frames of the animations and the still pictures of the slides.

    .venv/bin/python C1/C1_part1_book_figures.py      -> ../book/fig/C1_1/

Needs the finished animations and pictures of C1, part 1. The figures s29_a, s32_a and s35_a of the chapter are older
and are not made here.
"""
import os

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C1_1') + '/'

# (file, frame of an animation, name in the book)
FRAMES = [
    ('pictures/C1_part1_opening_jobs.png', 0, 'opening_jobs'),
    ('animations/C1_part1_slide03_opening_mono.gif', 0, 'opening_one_or_five'),
    ('animations/C1_part1_topic1_three_ways.gif', 60, 'topic1_three_ways'),
    ('pictures/C1_part1_topic1_misspelled.png', 0, 'topic1_misspelled'),
    ('animations/C1_part1_topic1_cancel.gif', 130, 'topic1_cancel'),
    ('pictures/C1_part1_topic1_worker.png', 0, 'topic1_worker'),
    ('animations/C1_part1_topic1_worker_measured.gif', 0, 'topic1_worker_measured'),
    ('animations/C1_part1_topic1_watchdog.gif', 99, 'topic1_watchdog'),
    ('pictures/C1_part1_topic1_open_network.png', 0, 'topic1_open_network'),
    ('animations/C1_part1_topic2_three_answers.gif', 0, 'topic2_three_answers'),
    ('animations/C1_part1_slide25_topic2_odom.gif', 185, 's25_a'),
    ('animations/C1_part1_topic2_late_pose.gif', 125, 'topic2_late_pose'),
    ('pictures/C1_part1_topic2_late_angle.png', 0, 'topic2_late_angle'),
    ('pictures/C1_part1_topic2_moment.png', 0, 'topic2_moment'),
    ('pictures/C1_part1_slide28_topic2_urdf.png', 0, 'topic2_urdf'),
    ('pictures/C1_part1_topic2_spin_test.png', 0, 'topic2_spin_test'),
    ('animations/C1_part1_topic3_replay.gif', 142, 'topic3_replay'),
    ('pictures/C1_part1_topic3_queue.png', 0, 'topic3_queue'),
    ('animations/C1_part1_slide41_simulation_ex1.gif', 109, 'exercise'),
    ('pictures/C1_part1_exercise_panel.png', 0, 'exercise_panel_experiments'),
    ('pictures/C1_part1_exercise_panel_run.png', 0, 'exercise_panel_run'),
    ('pictures/C1_part1_slide43_simulation_map_ok.png', 0, 's43_a'),
    ('pictures/C1_part1_slide43_simulation_map_bad.png', 0, 's43_b'),
    ('pictures/C1_part1_G1_stages.png', 0, 'G1_stages'),
    ('pictures/C1_part1_G2_bytes.png', 0, 'G2_bytes'),
    ('pictures/C1_part1_G3_parts.png', 0, 'G3_parts'),
    ('pictures/C1_part1_G3_states.png', 0, 'G3_states'),
    ('pictures/C1_part1_G4_round.png', 0, 'G4_round'),
    ('pictures/C1_part1_G4_gaps.png', 0, 'G4_gaps'),
    ('pictures/C1_part1_G6_waiting.png', 0, 'G6_waiting'),
    ('pictures/C1_part1_G6_chord.png', 0, 'G6_chord'),
    ('pictures/C1_part1_G7_mcap.png', 0, 'G7_mcap'),
    ('pictures/C1_part1_G8_age.png', 0, 'G8_age'),
]
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, f))
    if k:
        im.seek(min(k, im.n_frames - 1))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)

# ---------------------------------------------------------------- chart: gigabytes per hour
FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
    font_manager.fontManager.addfont(os.path.join(FONTS, f))
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 7.4, 'pdf.fonttype': 42, 'axes.linewidth': 0.6, 'axes.edgecolor': '#667480'})
H = 3600 / 1e9  # bytes per second -> gigabytes per hour
ROWS = [
    ('Laser scan', 1504 * 10 * H),
    ('3D laser', 200_000 * 16 * H),
    ('Camera, compressed', 100_000 * 30 * H),
    ('Depth camera, raw', 1280 * 720 * 2 * 30 * H),
    ('Camera, raw', 1280 * 720 * 3 * 30 * H),
]
fig, ax = plt.subplots(figsize=(4.25, 1.55))
for i, (name, v) in enumerate(ROWS):
    ax.barh(-i, v, 0.62, color='#E4572E')
    ax.text(v + 4, -i, f'{v:.2f}' if v < 1 else f'{v:.0f}', va='center', color='#16202A', weight='medium')
ax.set_yticks([-i for i in range(len(ROWS))], [r[0] for r in ROWS], color='#16202A')
ax.set_xlim(0, 330)
ax.set_xticks([])
ax.tick_params(length=0)
for side in ('top', 'right', 'bottom'):
    ax.spines[side].set_visible(False)
fig.savefig(FIG + 'topic3_gigabytes.pdf', bbox_inches='tight', pad_inches=0.02)
print('topic3_gigabytes', [round(v, 3) for _, v in ROWS])
