"""A3, part 2: the figures of the book chapter. They are the pictures of the slides, or single frames of the animations, made smaller for print,
and three drawings that the slides show with their own shapes: the chain of eight stations, the camera model, the delay budget.
Run it after a picture has changed. The three topic3_*.pdf charts have the data of the charts in the deck (A3_part2_chart_data.json)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from A3_part1_plot import save_png
from PIL import Image

OUT = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A3_2')
P, A = 'pictures/A3_part2_', 'animations/A3_part2_'

# name in the book: (file, frame or None)
FIGURES = {
    'opening_counter.png': (A + 'opening_counter.gif', 0),
    'opening_balance.png': (P + 'opening_balance.png', None),
    'topic3_balance.png': (P + 'topic3_balance.png', None),
    'topic5_balance.png': (P + 'topic5_balance.png', None),
    'topic6_balance.png': (P + 'topic6_balance.png', None),
    'topic3_alias.png': (P + 'slide06_topic3_alias.png', None),
    'topic3_filter_before.png': (P + 'topic3_filter_before.png', None),
    'topic3_digits.png': (P + 'topic3_digits.png', None),
    'topic3_standing_still.png': (P + 'topic3_standing_still.png', None),
    'topic3_median.png': (A + 'topic3_median_of_nine.gif', 0),
    'topic4_uart.png': (P + 'topic4_uart.png', None),
    'topic4_i2c_spi.png': (P + 'topic4_i2c_spi.png', None),
    'topic4_can.png': (A + 'slide13_topic4_can.gif', 0),
    'topic4_can_waits.png': (A + 'topic4_can_waits.gif', 0),
    'topic4_ethercat.png': (A + 'slide14_topic4_ecat.gif', 0),
    'topic4_two_bytes.png': (P + 'topic4_two_bytes.png', None),
    'topic4_one_minute_test.png': (P + 'topic4_one_minute_test.png', None),
    'topic5_targets.png': (P + 'slide19_topic5_targets.png', None),
    'topic5_offset.png': (P + 'topic5_offset.png', None),
    'topic5_many_points.png': (P + 'topic5_many_points.png', None),
    'topic5_lens_raw.jpg': (P + 'slide22_topic5_dist_raw.jpg', None),
    'topic5_lens_ok.jpg': (P + 'slide22_topic5_dist_ok.jpg', None),
    'topic5_boards.jpg': (P + 'slide23_topic5_cb.jpg', None),
    'topic5_laser_ok.jpg': (P + 'slide24_topic5_ext_ok.jpg', None),
    'topic5_laser_bad.jpg': (P + 'slide24_topic5_ext_bad.jpg', None),
    'topic6_belt.png': (A + 'slide27_topic6_late.gif', 126),
    'topic6_turning.png': (P + 'topic6_turning.png', None),
    'topic6_lost_picture.png': (P + 'topic6_lost_picture.png', None),
    'topic6_shutter.png': (A + 'slide29_topic6_roll.gif', 101),
    'topic6_clocks.png': (A + 'slide31_topic6_ptp.gif', 0),
    'topic6_between.png': (P + 'topic6_between.png', None),
    'topic9_leg.png': (P + 'slide37_topic9_leg.png', None),
    'exercise.png': (A + 'slide40_simulation_ex2.gif', -1),
    'stops.png': (P + 'slide42_simulation_stops.png', None),
    'G11_folding.png': (P + 'G11_folding.png', None),
    'G12_dither.png': (P + 'G12_dither.png', None),
    'G13_noise_and_delay.png': (P + 'G13_noise_and_delay.png', None),
    'G13_phase.png': (P + 'G13_phase.png', None),
    'G13_correlated.png': (P + 'G13_correlated.png', None),
    'G14_frame.png': (P + 'G14_frame.png', None),
    'G14_worst_case.png': (P + 'G14_worst_case.png', None),
    'G15_where.png': (P + 'G15_where_to_measure.png', None),
    'G16_left.png': (P + 'G16_what_is_left.png', None),
    'G17_error.png': (P + 'G17_error_in_picture.png', None),
    'G17_shift.png': (P + 'G17_delay_by_shifting.png', None),
    'G18_clocks.png': (P + 'G18_clocks.png', None),
}


def chain():
    """The eight stations between the counter and the program, as on the slide."""
    c = Cv(1860, 560)
    c.rrect(1, 1, 1858, 558, 18, fill=LT)
    st = [('Counter', 'the truth', INK, ''), ('Sensor', 'light to voltage', ACT, 'noise, offset'), ('Converter', '590 steps', ACT, 'A3.3'), ('Wire', 'bytes 4E 02', ACT, 'A3.4'),
          ('Driver', '0.590 m', THINK, 'A3.4'), ('Filter', 'the middle of nine', THINK, 'A3.3'), ('Calibration', 'missing!', THINK, 'A3.5'), ('Variable', '0.59', INK, 'how old? A3.6')]  # fmt: skip
    w, h = 380, 140
    for i, (a, b, col, below) in enumerate(st):
        r = i // 4
        x, y = 50 + (3 - i % 4 if r else i) * 460, 40 + r * 262
        c.rrect(x, y, w, h, 10, fill=col)
        c.text(x + w / 2, y + 60, a, 42, WHITE, True, 'c')
        c.text(x + w / 2, y + 108, b, 36, WHITE, False, 'c')
        if below:
            c.text(x + w / 2, y + h + 42, below, 34, GRY, False, 'c')
        if i % 4 < 3:
            c.arrow(*((x - 8, y + h / 2, x - 72, y + h / 2) if r else (x + w + 8, y + h / 2, x + w + 72, y + h / 2)), INK, 6, 22)
    c.arrow(50 + 3 * 460 + w - 30, 40 + h + 8, 50 + 3 * 460 + w - 30, 40 + 262 - 8, INK, 6, 22)
    return c


def pixel():
    """The camera model seen from above: a point X to the side and Z in front of the lens becomes the pixel u."""
    c = Cv(1240, 520)
    c.rrect(1, 1, 1238, 518, 18, fill=LT)
    ox, oy, px, qx, qy = 130, 300, 400, 1060, 110
    c.line([(ox, oy), (1190, oy)], GRY, 3, 1, [14, 10])
    c.line([(px, 80), (px, 440)], THINK, 12)
    c.line([(ox, oy), (qx, qy)], ACT, 5)
    c.circ(ox, oy, 24, fill=INK)
    c.circ(qx, qy, 24, fill=AMB)
    c.circ(px, oy + (qy - oy) * (px - ox) / (qx - ox), 15, fill=ACT)
    c.arrow(qx, oy - 6, qx, qy + 34, SENSE, 5, 18)
    c.arrow(ox + 4, 385, qx, 385, SENSE, 5, 18)
    c.arrow(ox + 4, 470, px - 8, 470, THINK, 5, 18)
    c.text(qx + 26, 220, 'X', 40, SENSE, True)
    c.text(700, 430, 'Z', 40, SENSE, True)
    c.text(238, 456, 'f', 40, THINK, True)
    c.text(px + 26, 210, 'u', 40, ACT, True)
    c.text(px, 60, 'picture', 33, THINK, True, 'c')
    c.text(ox, 356, 'lens', 33, INK, False, 'c')
    c.text(qx + 34, 104, 'cup', 35, INK, True)
    return c


def budget():
    """Where the time goes between the light and the movement, and three places for the time stamp."""
    c = Cv(1860, 470)
    c.rrect(1, 1, 1858, 468, 18, fill=LT)
    T = [('exposure', 10, SENSE), ('transfer', 25, SENSE), ('waiting', 20, GRY), ('neural network', 45, THINK), ('planning', 15, THINK), ('motor', 20, ACT)]
    k, x, y, h = 1780 / 135, 40, 90, 120
    for i, (n, ms, col) in enumerate(T):
        w = ms * k
        c.rrect(x, y, w - 4, h, 6, fill=col)
        c.text(x + w / 2 - 2, y + 74, f'{ms} ms' if ms > 10 else '10', 42, WHITE, True, 'c')
        c.text(x if i == 0 else x + w / 2, y - 26, n, 35, col, True, 'l' if i == 0 else 'c')
        x += w
    for t, col, a, b, al in ((5, GRN, 'right:', 'middle of the exposure', 'l'), (35, ACT, '“now” when it arrives', '30 ms too late', 'l'), (100, ACT, '“now” after the network', '95 ms too late', 'l')):
        q = 40 + t * k
        c.arrow(q, y + h + 110, q, y + h + 14, col, 7, 24)
        q = 40 if t == 5 else q - 40
        c.text(q, y + h + 162, a, 38, col, True, al)
        c.text(q, y + h + 210, b, 36, INK, False, al)
    return c


def small(im):
    few = im.getcolors(4096) is not None
    return im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) if few else im


for name, (file, frame) in FIGURES.items():
    im = Image.open(file)
    if frame is not None:
        im.seek(frame if frame >= 0 else im.n_frames + frame)
    im = im.convert('RGBA')
    im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im).convert('RGB')
    if name.endswith('.jpg'):
        im.save(f'{OUT}/{name}', quality=90, dpi=(300, 300))
    else:  # a picture with smooth colours keeps all of them; the drawings need only 256
        small(im).save(f'{OUT}/{name}', optimize=True, dpi=(300, 300))
for name, draw in (('opening_chain.png', chain), ('topic5_pixel.png', pixel), ('topic6_budget.png', budget)):
    save_png(draw(), f'{OUT}/{name}')
print(len(FIGURES) + 3, 'figures in', os.path.relpath(OUT, ROOT))
