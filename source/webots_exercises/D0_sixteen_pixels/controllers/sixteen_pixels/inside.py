"""Sends all weights to the card "Inside the network" of the control panel. You do not need to change this file."""
import json
import math
import time

last = [0.0]


def show_inside(panel, network, too_large=False, end=False, wait=0.12):
    """At most eight times per second, and always the newest weights at the end of the run. The page calculates with these numbers,
    so they are not rounded. Numbers that have become too large for the computer are sent as None."""
    robot, now = panel.robot, time.time()
    robot.pace = 0.1 if robot.getTime() < 60 else 0.02           # seconds for one round. After 60 rounds little changes, so go on faster
    row = lambda numbers: [v if math.isfinite(v) else None for v in numbers]
    message = {"t": "inside", "round": robot.getTime() - 1, "first": [row(w) for w in network.first], "first_bias": row(network.first_bias),
               "last": row(network.last), "last_bias": row([network.last_bias])[0]}
    lost = any(None in r for r in message["first"] + [message["first_bias"], message["last"], [message["last_bias"]]])
    message["too_large"] = too_large or lost
    robot.keep = json.dumps(message)              # a page that is opened later gets this one
    if end or now - last[0] > wait:
        last[0] = now
        robot.wwiSendText(robot.keep)
