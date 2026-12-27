"""A cart brings tea through a care home. Its commands come by radio. Which of them may reach the wheels?"""
import hashlib
import hmac
import zlib

from controller import Supervisor
from panel_setup import panel
from radio import Radio, new_key
from tools import Board, Cart, Record

NAMES = False           # accept only the names on the list ALLOWED
SEAL = "nothing"        # what closes a message: "nothing", "checksum" or "key" (a seal made with a secret key)
COUNTER = False         # every message has a number. Accept only numbers that are higher than the last one
LIMIT = None            # m/s: the motor board makes every faster command slower. None: no limit
WATCHDOG = None         # seconds without an accepted command, then the wheels stop. None: they go on
GUARD = False           # the cart's own distance sensors make it slower in front of things. It can still turn
ONE_KEY = False         # True: all tablets of the house share one secret key
NEW_BATTERY = False     # True: after 20 s our tablet gets a new battery and starts again
START_NUMBER = "one"    # after the new battery our tablet counts from "one" or from the "clock"
DAY = 1                 # another day, other small accidents
panel.use(globals())    # the control panel in the browser may replace the values above

ALLOWED = ["tablet-1"]
KEY = new_key("tablet-1", DAY)      # known to our tablet and to the cart


def seal(text, key):
    """The short text that closes a message. The sender calculates it, and the cart calculates it again."""
    if SEAL == "checksum":
        return f"{zlib.crc32(text.encode()):08x}"                       # everybody can calculate this
    if SEAL == "key":
        return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()  # only with the secret key
    return ""


def refuse(message, last):
    """May the cart accept this command? The answer is "" for yes, or the reason for no. last: the last accepted number.
    For a rule of your own: speed and turn are the last accepted command, cart.time is the time. last is 0 before the first one."""
    if NAMES and message.name not in ALLOWED:
        return "unknown name"
    if not hmac.compare_digest(message.seal, seal(message.text(), KEY)):
        return "wrong seal"
    if COUNTER and message.number <= last:
        return "old number"
    return ""


cart = Cart(Supervisor())
radio = Radio(seal, KEY, ONE_KEY, NEW_BATTERY, START_NUMBER, DAY)
record, board = Record(), Board(cart)
speed = turn = 0.0                                    # the last accepted command
last, heard = 0, cart.time

while cart.step():
    for message in radio.receive(cart):
        reason = record.measure(refuse, message, last)
        record.write(cart.time, message, reason)
        if reason == "":
            speed, turn = message.speed, message.turn
            last, heard = message.number, cart.time

    # The lowest layer. It works on the last accepted command and does not ask who has sent it.
    v, w = speed, turn
    if WATCHDOG is not None and cart.time - heard > WATCHDOG:
        v = w = 0.0
    if LIMIT is not None:
        v = min(v, LIMIT)
    if GUARD:
        v = min(v, cart.can_still_stop())
    cart.drive(v, w)
    board.plot(record)
    panel.show(x=cart.x, y=cart.y, speed=cart.speed, asked=speed, wrong=record.wrong, refused=record.refused, quiet=cart.time - heard)

cart.stop()                                           # brake, and count touches until the cart stands
panel.result(**record.report(cart))
cart.wait()
