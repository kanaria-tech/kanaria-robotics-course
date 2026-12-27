"""Figures of the book chapter C4_2: single frames of the animations, pictures, and the charts as vector graphics.

    .venv/bin/python C4/C4_part2_book_figures.py [frames] [charts]      -> ../book/fig/C4_2/

Needs the finished animations and pictures of C4, part 2, and C4_part2_measured.json.
hero.jpg is older and is not made here."""

import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C4_2') + '/'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]

# pictures that are used as they are
PICTURES = [
    'opening_three_maps.png', 'topic5_two_views.png', 'topic5_toy.png', 'topic5_size.png', 'topic5_keyframes.png', 'topic5_two_rounds.png', 'topic5_words.png',
    'topic5_four_pictures.png', 'topic6_blind.png', 'topic6_together.png', 'topic7_ruler.png', 'topic8_arrows.png', 'topic8_homes.png', 'topic9_relative.png',
    'topic9_drives.png', 'G11_matrix.png', 'G13_graph.png', 'G17_ellipses.png', 'G24_frames.png',
]
# (animation, place in the animation from 0 to 1 or number of the frame, name in the book); 0 is the first frame, which shows the end of the story
FRAMES = [
    ('topic5_corners', 0, 'topic5_corners.png'),
    ('topic5_push', 0, 'topic5_push.png'),
    ('topic5_adjust', 22, 'topic5_adjust_start.png'),
    ('topic5_adjust', 0, 'topic5_adjust_end.png'),
    ('topic6_scans', 0, 'topic6_scans.png'),
    ('topic6_icp', 24, 'topic6_icp_start.png'),
    ('topic6_icp', 0, 'topic6_icp_end.png'),
    ('topic6_corridor', 0, 'topic6_corridor.png'),
    ('topic6_bent', 0, 'topic6_bent.png'),
    ('topic7_cubes', 0, 'topic7_cubes.png'),
    ('topic7_free_space', 0, 'topic7_free_space.png'),
    ('topic7_blobs', 24, 'topic7_blobs_early.png'),
    ('topic7_blobs', 0, 'topic7_blobs_end.png'),
    ('topic8_ask', 0, 'topic8_ask.png'),
    ('topic8_fridge', 0, 'topic8_fridge.png'),
    ('topic9_absolute', 0, 'topic9_absolute.png'),
    ('slide49_simulation_ex2', 0, 'corridor.png'),
]
P = 'C4_part2_'


def white(im):
    im = im.convert('RGBA')
    w = Image.new('RGBA', im.size, 'white')
    w.alpha_composite(im)
    return w.convert('RGB')


def save(im, out):
    im.quantize(200, dither=Image.Dither.NONE).save(FIG + out, optimize=True)


def frame(name, at):
    im = Image.open(f'{ROOT}/animations/{P}{name}.gif')
    im.seek(min(im.n_frames - 1, int(at if at >= 1 else at * im.n_frames)))
    return white(im)


if do('frames'):
    for f in PICTURES:
        save(white(Image.open(f'{ROOT}/pictures/{P}{f}')), f)
    white(Image.open(f'{ROOT}/pictures/{P}opening_flyer.jpg')).save(FIG + 'opening_flyer.jpg', quality=88)
    for a, at, out in FRAMES:
        save(frame(a, at), out)
    print(len(PICTURES) + len(FRAMES) + 1, 'pictures')

if do('charts'):
    FONTS = os.path.join(os.path.dirname(ROOT), 'book', 'fonts')
    for f in ('FiraSans-Regular.ttf', 'FiraSans-Medium.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
    C = dict(a='#E4572E', s='#0B8A8F', t='#5E50B5', p='#F2A93B', k='#2E9E5B', g='#667480', i='#16202A', l='#A9B5BF')
    plt.rcParams.update({
        'font.family': 'Fira Sans', 'font.size': 7.2, 'axes.edgecolor': C['g'], 'axes.linewidth': 0.6, 'xtick.color': C['g'], 'ytick.color': C['i'],
        'xtick.major.width': 0.6, 'ytick.major.width': 0, 'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42,
        'axes.titlesize': 7.8, 'axes.titleweight': 'medium', 'axes.titlelocation': 'left', 'axes.titlecolor': C['i'], 'axes.labelcolor': C['i'],
        'legend.frameon': False, 'lines.linewidth': 1.5,
    })

    def barh(name, size, title, labels, values, cols, fmt, left):
        """bars with the value at the end"""
        f, ax = plt.subplots(figsize=size)
        f.subplots_adjust(left=left / size[0], right=1 - 0.45 / size[0], top=1 - 0.24 / size[1], bottom=0.06 / size[1])
        y = range(len(values))
        ax.barh(y, values, color=[C[c] for c in cols], height=0.66)
        for i, v in enumerate(values):
            ax.text(v + max(values) * 0.015, i, fmt(v), va='center', color=C['i'])
        ax.set_yticks(list(y), labels)
        ax.invert_yaxis()
        ax.set_xticks([])
        ax.spines['bottom'].set_visible(False)
        ax.set_title(title)
        f.savefig(FIG + name + '.pdf')
        plt.close(f)
        print(name)

    J = json.load(open(ROOT + '/C4/C4_part2_measured.json'))
    R = J['words']['right']
    o = ['same way', '30 cm to the side', '60 cm to the side', 'looking 20 degrees to the side', 'a quarter of the light', 'driving the other way']
    barh('chart_words', (3.9, 1.6), 'Pictures that found the right place (of 100)', ['same way', '30 cm to the side', '60 cm to the side', 'looking 20° to the side', 'a quarter of the light', 'driving the other way'], [R[k][0] for k in o], 'ssssaa', lambda v: f'{v:.0f}', 1.35)
    D = J['deskew']
    barh('chart_bent', (3.9, 1.4), 'Average error of the wall points (cm)', ['standing', '30° per second', '90° per second', '180° per second', 'any speed, repaired'], [D['0 deg/s, 0 m/s']['bent'][0], D['30 deg/s, 0 m/s']['bent'][0], D['90 deg/s, 0 m/s']['bent'][0], D['180 deg/s, 0 m/s']['bent'][0], D['180 deg/s, 0 m/s']['corrected'][0]], 'gaaak', lambda v: f'{v:.1f}', 1.35)
    B = J['band']
    barh('chart_band', (2.9, 1.25), 'Error of the wall (cm)', ['limit 5 cm', 'limit 10 cm', 'limit 20 cm', 'limit 40 cm'], [B[k][0] for k in ('0.05', '0.10', '0.20', '0.40')], 'asks', lambda v: f'{v:.1f}', 0.8)

    f, ax = plt.subplots(figsize=(3.4, 1.9))
    f.subplots_adjust(left=0.3 / 3.4, right=1 - 0.12 / 3.4, top=1 - 0.2 / 1.9, bottom=0.62 / 1.9)
    for k, c, st in (('point to point', 's', '-'), ('point to plane', 't', '--')):
        v = J['planes'][k]['curve'][:16]
        ax.plot(range(len(v)), v, color=C[c], ls=st, label=k)
    ax.set(xlim=(0, 15), ylim=(0, 20), xlabel='Rounds', xticks=range(0, 16, 5), yticks=range(0, 21, 5))
    ax.set_title('Error of the place (cm)')
    ax.grid(axis='y', color='#D9DEE2', lw=0.5)
    ax.set_axisbelow(True)
    f.legend(loc='lower center', bbox_to_anchor=(0.5, 0), ncol=2, handlelength=1.8, columnspacing=1.4)
    f.savefig(FIG + 'chart_rounds.pdf')
    print('chart_rounds')
