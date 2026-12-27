"""Figures of chapter A2_2 of the book: single frames of the animations as PNG, charts as PDF.

Run from the main folder, after the animations, the pictures and A2/A2_part2_chart_data.py:
    python3 A2/A2_part2_book_figures.py            # all
    python3 A2/A2_part2_book_figures.py charts     # only the charts
Output: ../book/fig/A2_2/
"""

import os, sys, json, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image

OUT = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A2_2') + '/'
which = sys.argv[1:]
do = lambda n: not which or n in which

# ------------------------------------------------------------------ frames and pictures
FRAMES = {  # name in the book: (animation, frame)
    'topic4_lever_low': ('topic4_lever', 143),
    'topic4_inertia': ('slide06_topic4_inertia', 147),
    'topic4_coupling': ('slide07_topic4_couple', 20),
    'topic4_stickslip': ('topic4_stickslip', 219),
    'topic4_time_step': ('slide11_topic4_euler', 210),
    'topic10_path_trajectory': ('topic10_path_trajectory', 126),
    'topic10_swing': ('slide14_topic10_swing', 100),
    'topic10_joint_or_line': ('slide17_topic10_jc', 12),
    'topic5_open_loop': ('topic5_open_loop', 142),
    'topic5_closed_loop': ('topic5_closed_loop', 60),
    'topic5_p_rest': ('topic5_p_bars', 0),
    'topic5_p_three': ('slide21_topic5_p', 0),
    'topic5_d': ('topic5_d_bars', 60),
    'topic5_i_end': ('topic5_i_bars', 0),
    'topic5_compare': ('topic5_compare', 0),
    'topic5_windup': ('topic5_windup', 92),
    'topic6_track': ('slide33_topic6_track', 14),
    'topic9_prices': ('slide41_topic9_lqr', 24),
    'topic9_plan_ahead': ('slide43_topic9_mpc', 93),
    'simulation_lift': ('exercise_first_second', 34),  # early in the run, before the arm comes to rest
}
PICTURES = {
    'opening_arm_of_today': 'opening_arm_of_today',
    'topic4_posture_up': 'slide05_topic4_g_up',
    'topic4_posture_work': 'slide05_topic4_g_work',
    'topic4_posture_out': 'slide05_topic4_g_out',
    'topic5_four_words': 'slide26_topic5_vocab',
    'topic6_drone': 'slide37_topic6_drone',
    'topic9_four_numbers': 'topic9_four_numbers',
    'G12_two_passes': 'G12_two_passes',
    'G17_circle': 'G17_circle',
}


def save(im, name):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        w = Image.new('RGB', im.size, 'white')
        w.paste(im, mask=im.split()[3])
        im = w
    if name.startswith('simulation'):  # like a photo
        im.convert('RGB').save(OUT + name + '.jpg', quality=92, subsampling=0)
        return
    im = im.convert('RGB').quantize(255, dither=Image.Dither.NONE)
    im.save(OUT + name + '.png', optimize=True)
    print(name + '.png', im.size)


if do('frames'):
    for n, (g, k) in FRAMES.items():
        im = Image.open(f'{ROOT}/animations/A2_part2_{g}.gif')
        im.seek(min(k, im.n_frames - 1))
        save(im.convert('RGB').copy(), n)
    for n, p in PICTURES.items():
        save(Image.open(f'{ROOT}/pictures/A2_part2_{p}.png'), n)

# ------------------------------------------------------------------ charts
for s in ('Regular', 'Medium', 'Bold', 'Italic'):
    fm.fontManager.addfont(f'{os.path.dirname(ROOT)}/book/fonts/FiraSans-{s}.ttf')
INK, GREY, LIGHT, PANEL = '#17212B', '#5F6E7B', '#D9DFE4', '#F1F4F6'
S, T, A, M, G = '#0B8A8F', '#5B51B8', '#E4572E', '#F2A93B', '#2E9E5B'
plt.rcParams.update({'font.family': 'Fira Sans', 'font.size': 8, 'axes.edgecolor': GREY, 'axes.linewidth': 0.6, 'xtick.color': GREY,
                     'ytick.color': GREY, 'axes.labelcolor': INK, 'text.color': INK, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
                     'pdf.fonttype': 42, 'axes.unicode_minus': True})


def chart(name, title, x, series, xt, size=(2.72, 2.3), xlim=None, ylim=None, ncol=2, hlines=(), extra=None, yticks=None, xticks=None):
    """series: (label, y values, colour) or (label, y values, colour, line style). Without a style each curve gets its own one, so that the chart can be read without colours."""
    STYLE = ["-", (0, (4, 1.5)), (0, (1.1, 1.1)), (0, (6, 1.3, 1.1, 1.3))]
    f, a = plt.subplots(figsize=size)
    for y, lab, col in hlines:
        a.axhline(y, color=col, lw=0.9, ls=(0, (3, 2)), zorder=1)
        if lab:
            a.text(1.0, y, lab, transform=a.get_yaxis_transform(), ha='right', va='bottom', fontsize=7, color=col)
    for i, s in enumerate(series):
        a.plot(x if len(s) < 5 else s[4], s[1], color=s[2], lw=1.4, ls=s[3] if len(s) > 3 else STYLE[i % 4], label=s[0], solid_capstyle='round')
    if extra:
        extra(a)
    a.set_title(title, loc='left', fontsize=8, color=INK, pad=6)
    a.set_xlabel(xt, fontsize=7.5, color=GREY)
    a.grid(axis='y', color=LIGHT, lw=0.5)
    a.set_axisbelow(True)
    for k in ('top', 'right'):
        a.spines[k].set_visible(False)
    a.set_xlim(*(xlim or (x[0], x[-1])))
    if ylim:
        a.set_ylim(*ylim)
    if yticks is not None:
        a.set_yticks(yticks)
    if xticks is not None:
        a.set_xticks(xticks)
    a.tick_params(length=2.5, labelsize=7.5)
    f.tight_layout(pad=0.3)
    if len(series) > 1:
        h = 0.115 * -(-len(series) // ncol) + 0.02
        f.subplots_adjust(bottom=f.subplotpars.bottom + h * 2.3 / size[1])
        f.legend(*a.get_legend_handles_labels(), loc='lower center', ncol=ncol, frameon=False, fontsize=7.5, handlelength=2.3, columnspacing=1.2, borderaxespad=0.0, handletextpad=0.5)
    f.savefig(OUT + name + '.pdf')
    plt.close(f)
    print(name + '.pdf')


if do('charts'):
    J = json.load(open(ROOT + '/A2/A2_part2_chart_data.json'))
    X = lambda k: [float(v) for v in J[k]]
    ANG = dict(ylim=(-95, 62), yticks=[-90, -60, -30, 0, 30, 60])
    LINE = [(0, '', G)]
    chart('topic10_profiles', 'Speed (m/s), 1 m in 2.5 s', X('tt'), [('Trapezoid', J['trv'], T), ('Minimum jerk', J['mjv'], S)], 'Time (s)', ylim=(0, 0.8))
    chart('topic10_short_moves', 'Speed (m/s), three distances', X('sm'), [('1 m', J['sm100'], T), ('0.25 m', J['sm25'], S), ('0.10 m', J['sm10'], A)], 'Time (s)', ylim=(0, 0.6), ncol=3)
    chart('topic10_spline', 'Angle of one joint (rad)', X('vt'), [('Spline', J['vs'], S), ('Stop at every point', J['vst'], T)], 'Time (s)', ylim=(0, 1.2),
          hlines=[(1.0, 'wall', A)], extra=lambda a: a.plot([0, 1, 2, 3], [0, 0.8, 0.9, 0.2], 'o', color=INK, ms=3.6, zorder=5, clip_on=False), xticks=[0, 1, 2, 3])
    chart('topic5_d_gains', 'Angle (degrees), Kp = 20', X('t2'), [('Kd = 3', J['kd3'], T), ('Kd = 0', J['kd0'], A), ('Kd = 1', J['kd1'], M), ('Kd = 8', J['kd8'], GREY)], 'Time (s)', hlines=LINE, **ANG)
    chart('topic5_i_gains', 'Angle (degrees), Kp = 20, Kd = 3', X('t3'), [('Ki = 0', J['ki0'], GREY), ('Ki = 10', J['ki10'], S), ('Ki = 40', J['ki40'], T), ('Ki = 120', J['ki120'], A)], 'Time (s)', hlines=LINE, **ANG)
    chart('topic5_noise', 'Torque ordered by the controller (Nm)', [2 * i for i in range(len(J['nu']))], [('With sensor noise', J['nu'], T), ('Torque that is needed', J['nu0'], GREY)], 'Time (ms)', ylim=(-2, 8))
    chart('topic5_loop_time', 'Angle (degrees), three loop times', X('t3'), [('2 ms', J['e2'], S), ('50 ms', J['e50'], T), ('80 ms', J['e80'], A)], 'Time (s)', hlines=LINE, ncol=3, **ANG)
    chart('topic6_inner_loop', 'Position, one step', X('ct'), [('10 times faster', J['c10'], S), ('3 times faster', J['c3'], T), ('equally fast', J['c1'], M), ('0.3 times as fast', J['c03'], A)], 'Time, in units of the outer loop', ylim=(0, 1.6), hlines=[(1, '', G)], size=(3.5, 2.3))
    chart('G13_energy', 'Energy, in percent of the start', X('et'), [('Old speed', J['eex'], A), ('New speed', J['ese'], S)], 'Time (s)', ylim=(0, 620))
    chart('G13_friction', 'Friction torque (Nm)', X('fw'), [('Complete', J['fr'], T), ('Coulomb and viscous', J['frc'], GREY)], 'Speed of the joint (rad/s)', ylim=(0, 1.2))
    chart('G14_s_curve', 'Acceleration (m/s²), 1 m', X('at'), [('Trapezoid', J['atr'], T), ('S-curve', J['asc'], S)], 'Time (s)', ylim=(-1.2, 1.2))
    chart('G14_spline_speed', 'Speed of the joint (rad/s)', X('vt'), [('Spline', J['vsv'], S), ('Stop at every point', J['vstv'], T)], 'Time (s)', ylim=(-1.6, 1.8), xticks=[0, 1, 2, 3])
    chart('G16_windup', 'Angle (degrees), Kp = 20, Ki = 120, Kd = 3', X('t3'), [('No protection', J['wind'], A), ('Back-calculation', J['wb'], M), ('Stop adding', J['ki120'], S), ('Limit of 5 Nm', J['wm'], T)], 'Time (s)', hlines=LINE, size=(3.5, 2.4), **ANG)
