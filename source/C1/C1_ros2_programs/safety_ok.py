import math

def must_stop(ranges, stop_at):
    seen = [r for r in ranges if not math.isnan(r)]
    return not seen or min(seen) < stop_at
