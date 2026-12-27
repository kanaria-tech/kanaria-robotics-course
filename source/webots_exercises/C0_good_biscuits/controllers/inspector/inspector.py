"""Only good biscuits: a camera looks down on a belt, and a boxing glove takes the bad ones off.

There is no network in this program. Every step is a rule that you can read, and the window of Webots shows the picture after each step.
"""
from panel_setup import panel
from tools import Factory
from vision import above, automatic, clean, find_things, numbers

# light
LIGHT = "morning"             # "morning", "sun" (in the afternoon the sun reaches the belt) or "hood" (afternoon, with a hood around the camera)
EXPOSURE = 4.0                # ms: how long the camera collects light for one picture
# which pixels belong to a biscuit?
LOOK_AT = "brightness"        # one number for each pixel: "brightness" or "red minus blue"
THRESHOLD = 100               # above this number a pixel belongs to a thing.  None: the program chooses the number for each picture
CLEAN = 0                     # pixels: rub out dots and fill gaps up to twice this size
IGNORE = 0                    # mm2: a smaller thing is a crumb and does not count
# is it a good biscuit?
SMALLEST = 2000               # mm2: a good biscuit has at least this area
DARKEST = 0                   # 0 to 255: a good biscuit has at least this mean brightness
SHIFT = 1                     # every shift has other biscuits
panel.use(globals())          # the control panel in the browser may replace the values above


def decide(things):
    """True: into the tray.  False: the glove takes it off the belt.

    Each thing has:  area (mm2), light (0 to 255), length and width (mm), holes, and full: which part of a rubber band around it does it fill?
    """
    if not things:
        return True                                          # nothing found: an empty belt?
    if len(things) > 1:
        return False                                         # more than one thing: crumbs, or a biscuit in pieces?
    thing = things[0]
    return thing.area >= SMALLEST and thing.light >= DARKEST


factory = Factory(panel, LIGHT, EXPOSURE, SHIFT)
while factory.next_place():
    picture = factory.take_picture()                         # step 1: light becomes numbers
    values = numbers(picture, LOOK_AT)                       #         one number for each pixel
    threshold = automatic(values) if THRESHOLD is None else THRESHOLD
    raw = above(values, threshold)                           # step 2: white or black
    white = clean(raw, CLEAN)                                # step 3: rub out dots, fill gaps
    things = [t for t in find_things(white, picture) if t.area >= IGNORE]                                # step 4: find the things and measure them
    factory.sort(decide(things), picture, values, threshold, raw, white, things)
panel.result(**factory.report())
