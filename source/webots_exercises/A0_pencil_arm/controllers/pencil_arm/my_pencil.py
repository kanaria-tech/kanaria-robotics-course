"""Your part. Set WALK = "mine", in the panel or in pencil_arm.py, and the program uses this function."""
from math import cos, radians, sin


def my_pencil(q1, q2, l1, l2):
    """Where is the pencil? Two angles in degrees and two lengths in centimetres go in, x and y come out.

    So far the walk ends at the elbow. The second link is missing. Its length is l2.
    In which direction does it point?
    """
    x = l1 * cos(radians(q1))                 # the first link: steps to the right
    y = l1 * sin(radians(q1))                 # the first link: steps up
    return x, y
