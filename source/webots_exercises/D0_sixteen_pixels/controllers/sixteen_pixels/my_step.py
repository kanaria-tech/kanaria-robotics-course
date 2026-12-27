"""Your part. Set STEP = "mine", in the panel or in sixteen_pixels.py, and the program uses this function for every weight."""


def my_step(weight, slope, rate):
    """Gives back the new value of one weight.

    slope   how fast the loss grows when this weight grows. If it is positive, the weight should become smaller.
    rate    the learning rate, a small number such as 0.02
    """
    return weight                             # this changes nothing, so nothing is learned. What belongs here?
