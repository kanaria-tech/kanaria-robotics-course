"""A robot arm lights twelve candles. The network answers with tokens, like a language model."""
from panel_setup import panel
from tools import Party

BINS = 16                 # into how many bins is each axis cut? RT-2 uses 256
CHUNK = 50                # movements per answer: 50 movements are one second
LARGEST = 6.0             # millimetres per movement and axis: the bins cover -LARGEST to +LARGEST
OUTPUT = "bins"           # "bins", "compressed" or "flow"
SECONDS_PER_TOKEN = 0.0   # 0: a computer without delay. 0.02: a large language model on a good graphics card
CAKE_SPEED = 0            # degrees per second: the cake stands on a turntable
SEED = 3                  # random numbers for the error of the camera
panel.use(globals())      # the control panel in the browser may replace the numbers above


def to_token(value):
    """Millimetres -> whole number between 0 and BINS - 1."""
    share = (value + LARGEST) / (2 * LARGEST)              # 0 = lowest value, 1 = highest value
    return max(0, min(BINS - 1, int(share * BINS)))


def to_value(token):
    """Whole number -> millimetres, the middle of the bin."""
    return (token + 0.5) / BINS * 2 * LARGEST - LARGEST


party = Party(panel, CAKE_SPEED, SEED)
while party.dark_candles():
    seen = party.look()                                    # where are the hand and the candles now?
    chunk = party.network(seen, CHUNK)                     # the right movements: [(x, y, z), (x, y, z), ...]

    if OUTPUT == "bins":
        tokens = [to_token(value) for movement in chunk for value in movement]
        values = [to_value(token) for token in tokens]
        chunk = list(zip(values[0::3], values[1::3], values[2::3]))
        thinking = len(tokens) * SECONDS_PER_TOKEN         # one token after the other
    elif OUTPUT == "compressed":
        tokens = party.compress(chunk)                     # waves instead of points, like JPEG
        chunk = party.expand(tokens, CHUNK)                # the arm gets only what the tokens say
        thinking = len(tokens) * SECONDS_PER_TOKEN
    else:
        tokens, chunk = [], party.flow(chunk)              # stands for the way from noise to movement
        thinking = 0.073 if SECONDS_PER_TOKEN else 0       # the time of pi0, the same for every length

    party.wait(thinking)                                   # the arm stands still while the network thinks
    party.execute(chunk, tokens)                           # and is blind while it moves
panel.result(**party.report())
