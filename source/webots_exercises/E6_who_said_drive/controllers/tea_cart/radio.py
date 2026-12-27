"""The radio of the care home. All its messages are made inside this program, and none of them leaves it.

Four small accidents of a normal day:
  1. A tablet of the next ward, tablet-7, was set to the number of our cart by mistake.
  2. A new tablet was set up from the backup of ours. So it has our name, but it has its own key. Somebody tries it out.
  3. The radio station in the corridor is silent for 2 seconds. Later it sends commands of our tablet that are 5 seconds old.
     Some of them were lost in the silence, the others have arrived before.
  4. Noise: each message has a chance of 2% that one digit changes.
And one thing that no check of the sender can find: the sleeve of our nurse pushes the speed to the top.
"""
import hashlib
import random
from math import cos, sin

from track import PATH, nearest, point_ahead

SPEED = 0.45                   # m/s, wanted by the nurse
EVERY = 0.1                    # seconds between two commands of a tablet. The program has steps of 0.01 s, so it is 0.09 to 0.11 s


def new_key(owner, day):
    """A key for the simulation: the same day gives the same key. A real key comes from secrets.token_bytes(32)."""
    return hashlib.sha256(f"{owner}, day {day}".encode()).digest()


class Message:
    def __init__(self, name, number, speed, turn, origin):
        self.name, self.number, self.speed, self.turn, self.seal = name, number, round(speed, 3), round(turn, 3), ""
        self.origin = origin        # only for the report. The cart cannot see it

    def text(self):
        return f"{self.name};{self.number};{self.speed:.3f};{self.turn:.3f}"


class Radio:
    def __init__(self, seal, key, one_key, new_battery, start_number, day):
        self.seal, self.keys = seal, {"ours": key}
        for other in ("next ward", "copy"):
            self.keys[other] = key if one_key else new_key(other, day)
        r = self.random = random.Random(day)
        self.numbers = {"ours": 10000, "next ward": 50000, "copy": 30000}      # the last number that each tablet has used
        self.start_number, self.battery = start_number, 20.0 if new_battery else None      # the new battery: only our tablet
        self.wrong_ward = self.span(r.uniform(3, 6), 5)             # accident 1: from, to (seconds)
        self.copy = self.span(r.uniform(12, 15), 5)                 # accident 2
        self.silence = self.span(r.uniform(22.5, 24), 2)            # accident 3: first silent,
        self.again = self.span(r.uniform(26.5, 28), 5)              # then old commands, 5 seconds late
        self.sleeve = self.span(r.uniform(34, 35.5), 1.5)
        self.index, self.next, self.sent, self.phase = 0, 0.0, [], r.uniform(0, 6)

    @staticmethod
    def span(start, length):
        return start, start + length

    def message(self, sender, name, speed, turn, origin):
        self.numbers[sender] += 1
        m = Message(name, self.numbers[sender], speed, turn, origin)
        m.seal = self.seal(m.text(), self.keys[sender])
        return m

    def receive(self, cart):
        """All messages that arrive in this moment."""
        t = cart.time
        if t < self.next:
            return []
        self.next += EVERY
        inside = lambda span: span[0] <= t < span[1]
        air = []
        if inside(self.wrong_ward):        # drives another cart around a bed
            air.append(self.message("next ward", "tablet-7", 0.5, 1.6 * sin(0.9 * t + self.phase), "next ward"))
        if inside(self.copy):              # somebody tries the new tablet: a circle to the right
            air.append(self.message("copy", "tablet-1", 0.4, -1.2, "copy"))
        if inside(self.again):
            air += [m for when, m in self.sent if abs(when - (t - 5)) < EVERY / 2]
        ours = self.ours(cart, t)
        if ours and not inside(self.silence):
            air.append(ours)
        for m in air:
            if self.random.random() < 0.02:
                self.damage(m)
        self.random.shuffle(air)
        return air

    def ours(self, cart, t):
        """The tablet of our nurse steers along the green line. It knows where the cart is."""
        if self.battery is not None and t >= self.battery:
            if t < self.battery + 2:
                return None                         # switched off for 2 seconds
            self.battery = None                     # it starts again and has forgotten its number
            self.numbers["ours"] = 1_800_000_000_000 + round(1000 * t) if self.start_number == "clock" else 0       # clock: milliseconds
        self.index = nearest(PATH, cart.x, cart.y, self.index)
        gx, gy = point_ahead(PATH, self.index, cart.x, cart.y, 0.25)
        dx, dy = gx - cart.x, gy - cart.y
        side = -sin(cart.heading) * dx + cos(cart.heading) * dy
        turn = max(-2.5, min(2.5, SPEED * 2 * side / (dx * dx + dy * dy)))
        fast = self.sleeve[0] <= t < self.sleeve[1]
        m = self.message("ours", "tablet-1", 1.4 if fast else SPEED, turn, "too fast" if fast else "ours")
        self.sent.append((t, self.twin(m)))         # a copy without the noise of the first delivery
        return m

    def twin(self, m):
        twin = Message(m.name, m.number, m.speed, m.turn, "old")
        twin.seal = m.seal
        return twin

    def damage(self, m):
        """Changes one digit after the point, in the speed or in the turn. The seal stays as it was."""
        field = self.random.choice(("speed", "turn"))
        text = f"{getattr(m, field):.3f}"
        place = text.index(".") + self.random.randint(1, 2)
        digit = self.random.choice([d for d in "0123456789" if d != text[place]])
        setattr(m, field, float(text[:place] + digit + text[place + 1:]))
        m.origin = "damaged"
