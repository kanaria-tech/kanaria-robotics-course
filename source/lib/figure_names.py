"""Full names of pictures whose short names are put together while a script runs.

full_name('b2_guide.gif') -> 'B2_part2_slide12_topic5_guide.gif'

The table is lib/figure_names.json. It has one line for every picture and animation of the course: short name -> full name.
The full name says where the picture is used: lecture, part, slide, topic. "topic5" in lecture B2 is topic B2.5."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
NAMES = json.load(open(ROOT + '/lib/figure_names.json', encoding='utf-8'))


def full_name(short):
    return NAMES.get(short, short)
