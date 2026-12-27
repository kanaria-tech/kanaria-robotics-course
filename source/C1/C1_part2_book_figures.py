"""Figures of the book chapter C1_2: single frames of the animations and the still pictures of the slides.

    .venv/bin/python C1/C1_part2_book_figures.py      -> ../book/fig/C1_2/

Needs the finished animations and pictures of C1, part 2.
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FIG = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'C1_2') + '/'

STILL = [
    'opening_desk_building', 'opening_wifi', 'topic4_silence', 'topic4_late', 'topic5_datagrams', 'topic5_whole_pictures',
    'topic5_age', 'topic5_repeat', 'topic5_clocks', 'topic6_memory', 'topic7_replay', 'topic8_cost', 'topic8_proof',
    'simulation_many_runs', 'G9_priority', 'G10_life', 'G11_repair', 'G12_routers', 'G13_buffer', 'G13_bursts', 'G14_four_times',
    'G15_parts', 'G16_frame', 'G18_packet', 'G18_frames', 'exercise_panel', 'exercise_panel_run',
]
# (animation, frame, name in the book)
FRAMES = [
    ('C1_part2_slide05_topic4_swap.gif', 90, 'topic4_swap'),
    ('C1_part2_topic4_round.gif', 0, 'topic4_round'),
    ('C1_part2_topic4_mux.gif', 0, 'topic4_mux'),
    ('C1_part2_topic5_discovery.gif', 0, 'topic5_discovery'),
    ('C1_part2_topic5_call_to_all.gif', 40, 'topic5_call_to_all'),
    ('C1_part2_slide17_topic5_frag.gif', 0, 'topic5_pieces'),
    ('C1_part2_slide22_topic6_agent.gif', 0, 'topic6_agent'),
    ('C1_part2_slide26_topic6_watch.gif', 0, 'topic6_watchdog'),
    ('C1_part2_topic7_server.gif', 0, 'topic7_server'),
    ('C1_part2_slide43_simulation_ex2.gif', 0, 'exercise'),
]
for name in STILL:
    im = Image.open(os.path.join(ROOT, 'pictures', f'C1_part2_{name}.png'))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size)
for f, k, name in FRAMES:
    im = Image.open(os.path.join(ROOT, 'animations', f))
    im.seek(min(k, im.n_frames - 1))
    im.convert('RGB').save(FIG + name + '.png', optimize=True)
    print(name, im.size, 'frame', k, 'of', im.n_frames)
