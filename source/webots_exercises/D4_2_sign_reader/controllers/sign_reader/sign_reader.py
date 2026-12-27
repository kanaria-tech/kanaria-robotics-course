"""A cart reads arrows and passes ten walls of foam on the correct side. Its computer is slow.

First find out where the time goes. Then change one line at a time.
"""
from networks import Binary, Ordinary
from panel_setup import panel
from tools import Cart, find_sign

SPEED = 1.0              # m/s
QUEUE = "all"            # "all": work on every picture, one after the other.  "newest": throw old ones away
NETWORK = "float"        # "float" (32 bits), "int8" or "binary" (1 bit)
LOG = "picture"          # what is written to the memory card: "picture", "text" or "nothing"
PICTURE = 160            # width of the picture in pixels: 160 or 80
START = 0                # centimetres: the cart starts so much further back, and takes its pictures at other places
panel.use(globals())     # the control panel in the browser may replace the values above


def neuron(inputs, weights, n, threshold):
    """One binary neuron: n inputs and n weights, packed into two whole numbers.

    A bit means +1 or -1.  Equal bits give +1 (agree), different bits give -1.
    """
    different = bin(inputs ^ weights).count("1")     # XOR, then count the ones
    agree = n - different                            # the same as counting XNOR
    return agree >= threshold


network = Binary(neuron) if NETWORK == "binary" else Ordinary(NETWORK)
cart = Cart(panel, SPEED, QUEUE, LOG, PICTURE, START)

while cart.step():
    if cart.computer_is_free():
        picture = cart.next_picture()                # stage 1: camera
        if picture is None:
            continue
        bits = find_sign(picture)                    # stage 2: 24 x 24 black-and-white pixels, or None
        cart.clock("find sign")
        answer = network(bits) if bits is not None else "no sign"
        cart.clock("network", NETWORK)               # stage 3
        cart.answer(answer, bits)                    # stage 4: write the log, then steer
panel.result(**cart.report(network))
