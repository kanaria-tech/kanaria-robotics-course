"""The trip of the exercise "Home in time" without Webots: the same battery, the same street (tools.py of the exercise).

    .venv/bin/python A5/A5_part2_battery_simulation.py      # results for many reserves
"""
import os
import sys
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.modules['controller'] = types.ModuleType('controller')
sys.modules['controller'].Supervisor = None
sys.path.insert(0, ROOT + '/webots_exercises/A5_2_home_in_time/controllers/courier')
import tools as T  # noqa: E402


def half(gauge, distance):
    return gauge < 18


def smart(speed, load, reserve):
    """The rule "plan". It knows the parcels only if load is given."""
    flat, up = T.power(speed, load, 0), T.power(speed, load, T.GRADE)
    return lambda g, d: g < (max(0, d - T.HILL) * flat + min(d, T.HILL) * up) / speed / 3600 + reserve


def drive(rule, speed=1, load=0, cold=False, wh=36.0, trace=None):
    trip, going_home = T.Trip(speed, load, cold, wh), False
    while not trip.finished:
        going_home = going_home or rule(trip.gauge, trip.distance) or trip.at_the_end
        trip.go(going_home, 1.2)  # s between two questions, as in Webots
        if trace is not None:
            trace.append((trip.distance, trip.gauge, going_home))
    return trip


def words(trip):
    end = 'home' if trip.home else f'off at {trip.distance:.1f} m'
    b = trip.battery
    return (f'{end}, farthest {trip.farthest:.1f} m, gauge {trip.gauge:.2f} Wh, {trip.seconds / 60:.1f} min, {b.volt:.3f} V, '
            f'heat {b.heat:.1f}, still inside {b.really - b.used - b.heat:.1f} Wh')


if __name__ == '__main__':
    print('half', words(drive(half)))
    for v in (0.5, 1, 1.5, 2):
        for r in (3, 4, 5, 6):
            print(v, 'm/s, reserve', r, words(drive(smart(v, 0, r), v)))
    for r in (3, 10, 12, 13, 13.5, 14, 14.5, 15):
        print('cold, reserve', r, words(drive(smart(1, 0, r), cold=True)))
    print('cold, reserve 14, 1.1 m/s', words(drive(smart(1.1, 0, 14), 1.1, cold=True)))
    print('20 kg', words(drive(smart(1, 0, 3), load=20)))
    print('20 kg, and the rule knows it', words(drive(smart(1, 20, 3), load=20)))
