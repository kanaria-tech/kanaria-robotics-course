"""Figures of the book chapter C3_1: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python C3/C3_part1_book_figures.py [frames] [charts]      -> ../book/fig/C3_1/

Needs the finished animations and pictures of C3, part 1, C3_part1_marker_detection.json and C3_part1_object_detection.json.
dock.png (the exercise in Webots) is older and is not made here."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C3_1') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

P = 'C3_part1_'
# (file, frame of an animation, name in the book)
FRAMES = [
    ('animations/' + P + 'topic1_numbers.gif', 0, 'topic1_numbers.png'),
    ('pictures/' + P + 'topic1_rgb.png', 0, 'topic1_rgb.png'),
    ('pictures/' + P + 'topic1_edge.png', 0, 'topic1_edge.png'),
    ('pictures/' + P + 'topic1_all_edges.jpg', 0, 'topic1_all_edges.jpg'),
    ('pictures/' + P + 'topic1_cup.jpg', 0, 'topic1_cup.jpg'),
    ('pictures/' + P + 'opening_scene.jpg', 0, 'opening_scene.jpg'),
    ('animations/' + P + 'topic1_ray.gif', 0, 'topic1_ray.png'),
    ('pictures/' + P + 'topic1_lens.png', 0, 'topic1_lens.png'),
    ('pictures/' + P + 'topic1_back.jpg', 0, 'topic1_back.jpg'),
    ('animations/' + P + 'slide08_topic1_floor.gif', 0, 'topic1_floor.png'),
    ('animations/' + P + 'topic1_search.gif', 0, 'topic1_search.png'),
    ('pictures/' + P + 'slide10_topic1_st_d.jpg', 0, 'topic1_stereo.jpg'),
    ('pictures/' + P + 'slide03_opening_rgb.jpg', 0, 'topic1_room.jpg'),
    ('pictures/' + P + 'slide11_topic1_dep.jpg', 0, 'topic1_depth.jpg'),
    ('pictures/' + P + 'slide11_topic1_cloud.jpg', 0, 'topic1_cloud.jpg'),
    ('pictures/' + P + 'topic1_scale.png', 0, 'topic1_scale.png'),
    ('pictures/' + P + 'slide15_topic6_pipe.png', 0, 'topic6_steps.png'),
    ('pictures/' + P + 'topic6_known.png', 0, 'topic6_known.png'),
    ('animations/' + P + 'slide16_topic6_pnp.gif', 0, 'topic6_pnp.png'),
    ('pictures/' + P + 'topic6_edges.png', 0, 'topic6_edges.png'),
    ('pictures/' + P + 'slide19_topic6_flip.png', 0, 'topic6_flip.png'),
    ('pictures/' + P + 'slide22_topic7_patch.png', 0, 'topic7_corner.png'),
    ('pictures/' + P + 'slide23_topic7_m_all.jpg', 0, 'topic7_all_pairs.jpg'),
    ('pictures/' + P + 'slide25_topic7_m_in.jpg', 0, 'topic7_good_pairs.jpg'),
    ('animations/' + P + 'slide24_topic7_ransac.gif', 0, 'topic7_ransac.png'),
    ('animations/' + P + 'slide26_topic7_flow.gif', 0, 'topic7_flow.png'),
    ('pictures/' + P + 'slide27_topic7_pat.png', 0, 'topic7_patterns.png'),
    ('animations/' + P + 'slide29_topic7_vo.gif', 0, 'topic7_odometry.png'),
    ('pictures/' + P + 'slide32_topic5_q1.jpg', 0, 'topic5_classification.jpg'),
    ('pictures/' + P + 'slide32_topic5_q2.jpg', 0, 'topic5_detection.jpg'),
    ('pictures/' + P + 'slide32_topic5_q3.jpg', 0, 'topic5_semantic.jpg'),
    ('pictures/' + P + 'slide32_topic5_q4.jpg', 0, 'topic5_instance.jpg'),
    ('pictures/' + P + 'topic5_net.png', 0, 'topic5_net.png'),
    ('pictures/' + P + 'topic5_missed.jpg', 0, 'topic5_missed.jpg'),
    ('pictures/' + P + 'slide34_topic5_nms1.jpg', 0, 'topic5_33_boxes.jpg'),
    ('pictures/' + P + 'slide34_topic5_nms2.jpg', 0, 'topic5_4_boxes.jpg'),
    ('pictures/' + P + 'topic5_waffle.png', 0, 'topic5_found.png'),
    ('pictures/' + P + 'topic5_cup_depth.png', 0, 'topic5_cup_depth.png'),
    ('pictures/' + P + 'slide41_topic5_trap.png', 0, 'topic5_hidden_chair.png'),
    ('pictures/' + P + 'slide42_topic5_free.jpg', 0, 'topic5_free.jpg'),
    ('pictures/' + P + 'topic5_mask_names.png', 0, 'topic5_mask_names.png'),
    ('pictures/' + P + 'topic5_mask_rooms.jpg', 0, 'topic5_mask_rooms.jpg'),
    ('pictures/' + P + 'topic5_mask_count.png', 0, 'topic5_mask_count.png'),
    ('pictures/' + P + 'topic5_mask_trap.png', 0, 'topic5_mask_trap.png'),
    ('pictures/' + P + 'topic5_mask_help.png', 0, 'topic5_mask_help.png'),
    ('pictures/' + P + 'topic5_mask_distance.png', 0, 'topic5_mask_distance.png'),
    ('pictures/' + P + 'topic5_mask_light.png', 0, 'topic5_mask_light.png'),
    ('pictures/' + P + 'G1_distortion.jpg', 0, 'G1_distortion.jpg'),
    ('pictures/' + P + 'G2_corner.png', 0, 'G2_corner.png'),
    ('pictures/' + P + 'G2_track.png', 0, 'G2_track.png'),
    ('pictures/' + P + 'G4_epipolar.jpg', 0, 'G4_epipolar.jpg'),
    ('pictures/' + P + 'G4_homography.jpg', 0, 'G4_homography.jpg'),
    ('pictures/' + P + 'G4_triangle.png', 0, 'G4_triangle.png'),
    ('pictures/' + P + 'G5_error.png', 0, 'G5_error.png'),
    ('pictures/' + P + 'G6_two_valleys.png', 0, 'G6_two_valleys.png'),
    ('pictures/' + P + 'G8_augment.jpg', 0, 'G8_augment.jpg'),
    ('pictures/' + P + 'G9_curves.png', 0, 'G9_curves.png'),
]
if do('frames'):
    for src, frame, out in FRAMES:
        im = Image.open(os.path.join(ROOT, src))
        im.seek(frame)
        if im.mode in ('RGBA', 'P'):
            im = im.convert('RGBA')
            white = Image.new('RGBA', im.size, 'white')
            white.alpha_composite(im)
            im = white
        im = im.convert('RGB')
        if out.endswith('.jpg'):
            im.save(FIG + out, quality=90)
        else:
            im.quantize(160, dither=Image.Dither.NONE).save(FIG + out, optimize=True)
    # one picture of the loop "guess, compare, move" in which the two squares are still apart
    im = Image.open(ROOT + '/animations/' + P + 'topic6_poses.gif')
    im.seek(26)  # the first guess
    im.convert('RGB').quantize(160, dither=Image.Dither.NONE).save(FIG + 'topic6_guess.png', optimize=True)
    # the six spoiled pictures in one strip, without the boxes, so that the reader can guess first
    W, H = 480, 300
    strip = Image.new('RGB', (3 * W + 2 * 16, 2 * H + 16), 'white')
    for i, n in enumerate(('good', 'dark', 'glare', 'low', 'blur', 'up')):
        strip.paste(Image.open(f'{ROOT}/pictures/{P}topic5_plain_{n}.jpg').convert('RGB').resize((W, H), Image.Resampling.LANCZOS), ((i % 3) * (W + 16), (i // 3) * (H + 16)))
    strip.save(FIG + 'topic5_spoiled.jpg', quality=90)
    # the five jobs of a mask in one strip
    W, H = 420, 315
    strip = Image.new('RGB', (5 * W + 4 * 14, H), 'white')
    for i, n in enumerate(('floor', 'cup', 'stain', 'cable', 'people')):
        strip.paste(Image.open(f'{ROOT}/pictures/{P}topic5_job_{n}.jpg').convert('RGB').resize((W, H), Image.Resampling.LANCZOS), (i * (W + 14), 0))
    strip.save(FIG + 'topic5_mask_jobs.jpg', quality=90)
    print(len(FRAMES) + 3, 'pictures')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B5BF')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['g'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })

    def chart(name, size, title, xl, series, xlim, ylim, xt, yt, leg=0):
        f, ax = plt.subplots(figsize=size)
        f.subplots_adjust(left=0.24 / size[0], right=1 - 0.1 / size[0], top=1 - 0.2 / size[1], bottom=0.62 / size[1])
        for lab, x, y, col, *st in series:
            ax.plot(x, y, color=C[col], label=lab, ls=st[0] if st else '-')
        ax.set(xlim=xlim, ylim=ylim, xlabel=xl)
        ax.set_title(title)
        ax.grid(axis='y', color='#D9DEE2', lw=0.5)
        ax.set_axisbelow(True)
        ax.set_xticks(list(xt))
        ax.set_yticks(list(yt))
        if leg:
            f.legend(loc='lower center', bbox_to_anchor=(0.5, 0), ncol=leg, handlelength=1.6, columnspacing=1.4)
        f.savefig(FIG + name + '.pdf')  # no tight box: charts side by side keep the same size
        plt.close(f)
        print(name)

    A = json.load(open(ROOT + '/C3/C3_part1_marker_detection.json'))['acc']
    x = [r[0] for r in A]
    chart('chart_place', (2.7, 1.95), 'Error of the place in centimetres', 'Distance to the marker (m)', [('distance', x, [r[3] for r in A], 'a'), ('sideways', x, [r[4] for r in A], 's')], (0, 5), (0, 15), range(6), (0, 5, 10, 15), 2)
    chart('chart_angle', (2.7, 1.95), 'Error of the angle in degrees', 'Distance to the marker (m)', [('half are better', x, [r[5] for r in A], 's'), ('9 of 10 are better', x, [r[6] for r in A], 'a', '--')], (0, 5), (0, 50), range(6), range(0, 51, 10), 2)
    import numpy as np
    # the drift of C3.G7: the same simulation as in C3_part1_numbers.py
    rng = np.random.default_rng(1)
    a = np.cumsum(np.radians(0.1) * rng.normal(size=(2000, 2000)), 1)
    l = 0.05 + 0.001 * rng.normal(size=(2000, 2000))
    side, along = np.std(np.cumsum(l * np.sin(a), 1), 0), np.std(np.cumsum(l, 1), 0)
    s = 0.05 * np.arange(1, 2001)
    chart('G7_drift', (4.25, 1.95), 'Typical error in metres', 'Way driven (m)', [('from the lengths', s, along, 's'), ('to the side, from the angles', s, side, 'a')], (0, 100), (0, 5), range(0, 101, 20), range(6), 2)

    # masks: more pictures or more rooms? Eight trainings for each point
    M = json.load(open(ROOT + '/C3/C3_part1_masks_numbers.json'))['summary']
    f, ax = plt.subplots(figsize=(4.6, 2.2))
    f.subplots_adjust(left=0.07, right=0.68, top=0.9, bottom=0.17)
    N_ = (5, 20, 80, 320)
    for kind, where, col, ls, lab, dy in (('one', 'same', 'g', '--', 'one room,\ntest in the same room', 0.03), ('eight', 'new', 'k', '-', 'several rooms,\ntest in new rooms', -0.05), ('one', 'new', 'a', '-', 'one room,\ntest in new rooms', 0)):
        q = [M[f'rooms/{kind}/{n}'][where] for n in N_]
        ax.plot(range(4), [v['median'] for v in q], color=C[col], ls=ls)
        if where == 'new':
            [ax.plot([i + (0.05 if kind == 'eight' else -0.05)] * len(v['all']), v['all'], 'o', ms=3.4, color=C[col], mec='white', mew=0.5) for i, v in enumerate(q)]
        ax.text(3.2, q[-1]['median'] + dy, lab, color=C[col], va='center', fontsize=7)
    ax.set(xlim=(-0.3, 3.15), ylim=(-0.03, 1.03), xlabel='number of labelled pictures')
    ax.set_title('IoU of the floor')
    ax.set_xticks(range(4), [str(n) for n in N_])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_axisbelow(True)
    f.savefig(FIG + 'topic5_mask_curves.pdf')
    plt.close(f)
    print('topic5_mask_curves')
