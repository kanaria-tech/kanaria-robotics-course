"""The heart of a safety node, without ROS and without a robot. There are two bugs in one line."""


def must_stop(ranges, stop_at):
    """ranges: distances in metres straight ahead. True means: stop now."""
    return min(ranges) < stop_at
