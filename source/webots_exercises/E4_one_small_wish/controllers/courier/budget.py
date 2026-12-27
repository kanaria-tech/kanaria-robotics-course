"""The six budgets of the courier. Works without Webots too:   python3 budget.py

The prices, masses and powers are typical example values, not offers of a company.
"""
from math import radians, sin

G = 9.81
#                 mass kg   price     energy Wh
BATTERIES = {"small":  (2.0,   220,   240),
             "medium": (3.8,   380,   480),
             "large":  (7.4,   690,   960),
             "extra":  (14.5, 1250,  1920)}
#                 mass kg   price     push N (all wheels together, all day long)
MOTORS = {"small":  (2.0,   320,    28),
          "strong": (3.4,   620,    48)}
#                 mass kg   price     power W   speed (times faster than the small board)
COMPUTERS = {"small board":    (0.3,   90,    8,   1),
             "robot computer": (0.9,  600,   25,   6),
             "desktop PC":     (6.0, 1500,  180,  25)}
#                 sees a person from m    work: milliseconds on the small board
NETWORKS = {"simple":     (2.2,    80),
            "good":       (3.2,   480),
            "excellent":  (4.5,  1920),
            "compressed": (4.2,   640)}
FRAME = (12.5, 1130, 12)      # frame, wheels, cover, laser, camera, router: kg, price, W
BOX = 5.0                     # kg, the cooling box with the samples
ROUTE, SLOPE = 30.0, 5.0      # metres, degrees
ROLL, GEAR = 0.02, 0.5        # rolling resistance, efficiency from battery to wheel
BRAKES = 1.0                  # metres per second squared, more would tip the box over
USABLE, DUTY = 0.8, 0.5       # part of the battery that we use, part of the day that it drives

# what the hospital allows
TRIP, STOP, HOURS, MASS, PRICE = 35.0, 1.4, 8.0, 30.0, 3000


def budget(speed, battery, motor, computer, eyes):
    """Everything we can calculate before we buy a single part."""
    bat, mot, com, eye = BATTERIES[battery], MOTORS[motor], COMPUTERS[computer], NETWORKS[eyes]
    mass = FRAME[0] + bat[0] + mot[0] + com[0]
    full = mass + BOX
    rolling = ROLL * full * G                                   # newtons
    power = FRAME[2] + com[2] + DUTY * rolling * speed / GEAR   # watts, average of the day
    think = eye[1] / com[3] / 1000                              # seconds for one picture
    react = 0.033 + 2 * think + 0.070                           # worst case: it just missed the last picture
    return {"sees": eye[0], "mass": mass, "power": power, "think": think, "react": react,
            "price": FRAME[1] + bat[1] + mot[1] + com[1],
            "trip": ROUTE / speed + 2 * speed / BRAKES + 5,     # driving, starting twice, waiting for a person
            "stop": speed * react + speed ** 2 / (2 * BRAKES),  # reaction and braking
            "need": HOURS * power, "have": USABLE * bat[2],     # watt hours
            "climb": full * G * sin(radians(SLOPE)) + rolling, "push": mot[2]}


def check(b):
    """List of (name, used, allowed, unit)."""
    return [("time for one trip", b["trip"], TRIP, "s"),
            ("way until it stands", b["stop"], STOP, "m"),
            ("energy for 8 hours", b["need"], b["have"], "Wh"),
            ("mass without the box", b["mass"], MASS, "kg"),
            ("push on the ramp", b["climb"], b["push"], "N"),
            ("price of the parts", b["price"], PRICE, "euros")]


def percent(part):
    """Near the limit with one more digit: 100.3% is too much."""
    return f"{part:.1f}%" if 99 <= part <= 101 and part != 100 else f"{part:.0f}%"


def show(speed, battery, motor, computer, eyes, see_from):
    b = budget(speed, battery, motor, computer, eyes)
    rows = check(b)
    print(f"\n{'BUDGET':22}{'used':>8}{'allowed':>9}{'':8}{'part':>6}")
    for name, used, allowed, unit in rows:
        digits = 2 if unit == "m" else 0 if used > 100 else 1
        print(f"{name:22}{used:8.{digits}f}{allowed:9.{digits}f} {unit:7}{percent(100 * used / allowed):>6}"
              + ("" if used <= allowed else "   <<< BROKEN"))
    wish = b["sees"] >= see_from
    print(f"It sees a person from {b['sees']:.1f} m. The wish is {see_from:.1f} m" + (": ok" if wish else "   <<< NOT FULFILLED"))
    print(f"Reaction {b['react']:.2f} s, average power {b['power']:.0f} W, "
          f"broken budgets: {sum(r[1] > r[2] for r in rows)}\n")
    return b, rows


if __name__ == "__main__":
    print("Today:", end="")
    show(1.2, "medium", "small", "small board", "simple", see_from=2.0)
