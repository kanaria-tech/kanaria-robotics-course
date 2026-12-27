"""Replay a recording without Webots and without a robot:

    python3 replay.py                               the drive as delivered
    python3 replay.py recordings/last_run.jsonl     your last run in Webots

The navigator of the robot (controllers/mail/navigator.py) gets the recorded messages again, with four values of STOP_AT.
The questions: when does it say "stop" for the first time? And up to which moment does the recording fit?
A recording fits as long as the navigator gives the same commands at the same moments as the recorded one.
After that the robot would have been at other places, and its laser would have seen other things.
"""
import json
import math
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "controllers", "mail"))
import tinyros as ros                        # noqa: E402
from navigator import Navigator              # noqa: E402


def is_stop(command):
    return command["v"] == 0 and command["w"] == 0


def replay(messages, stop_at, speed):
    """Two answers: (seconds, x, y) of the first stop command, and the first moment with a command that is not the recorded one,
    is missing in the recording, or stands only in the recording. Each of them can be None."""
    ros.nodes.clear()
    ros.subscribers.clear()
    worker, odom, stop, old, new = ros.Executor(), None, None, defaultdict(list), defaultdict(list)
    Navigator(worker, stop_at, speed)
    ros.Node("listener", worker).create_subscription("/cmd_vel", lambda command: new[ros.now].append(command))
    for m in messages:
        if m["topic"] == "/cmd_vel":
            old[m["t"]].append(m["msg"])              # the old commands are not played, the navigator gives new ones
        if m["topic"] in ("/scan", "/odom"):
            ros.now = m["t"]
            ros.Publisher(m["topic"]).publish(m["msg"])
            ros.spin_once(m["t"], [worker])
            odom = m["msg"] if m["topic"] == "/odom" else odom
            if stop is None and any(is_stop(command) for command in new[m["t"]]):
                stop = m["t"], odom["x"], odom["y"]
    return stop, next((t for t in sorted(set(old) | set(new)) if old[t] != new[t]), None)


path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "recordings", "as_delivered.jsonl")
with open(path, encoding="utf-8") as file:
    recording = [json.loads(line) for line in file]
if not any(m["topic"] == "/scan" for m in recording):
    sys.exit("There is no scan in this recording.")
print(f"{len(recording)} messages, {recording[-1]['t']:.1f} seconds, {os.path.getsize(path) / 1000:.0f} kB")

commands = [m for m in recording if m["topic"] == "/cmd_vel"]
speed = max([m["msg"]["v"] for m in commands], default=0) or 1.0       # the recorded robot had this SPEED
old = next((m["t"] for m in commands if is_stop(m["msg"])), None)
print(f"The recorded navigator drove with {speed} m/s and " + (f"said stop after {old:.1f} s." if old else "never said stop."))
for limit in (0.4, 0.6, 0.8, 1.2):
    stop, parted = replay(recording, limit, speed)
    if old and (stop is None or stop[0] > old + 1e-6):
        print(f"STOP_AT = {limit}: drives on where the recorded robot stopped. What comes then, this recording cannot say.")
    elif stop is None:
        print(f"STOP_AT = {limit}: no stop command in this recording.")
    else:
        print(f"STOP_AT = {limit}: first stop command after {stop[0]:.1f} s at x = {stop[1]:.2f} m, y = {stop[2]:.2f} m.")
    if parted is not None and parted < min(stop[0] if stop else math.inf, old or math.inf) - 1e-6:
        print(f"    But its commands fit the recorded ones only up to {parted:.1f} s. After that the recording belongs to another drive.")
