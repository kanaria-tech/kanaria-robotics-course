"""The museum at night. A guard robot drives one round and draws the map while it drives: a small SLAM program."""
from panel_setup import draw_map_on_panel, panel
from tools import Guard, compose, distance, match, relative, report, save, share_the_error

MATCH = True            # correct the wheels with the laser
CLOSE_LOOP = True       # recognise the start and repair the whole round
CELL = 0.05             # side of one square of the map in metres: 0.05, 0.10, 0.20 or 0.40
HIT = 0.85              # a beam ends in this square: so many points more for "wall"
MISS = 0.40             # a beam passes through this square: so many points more for "free"
VISITOR = False         # somebody walks through the museum
SEED = 4                # another number: other random errors of wheels and laser
panel.use(globals())    # the control panel in the browser may replace the values above


def update(value, beam_ends_here):
    """The memory of one square. 0: nothing is known, positive: probably wall, negative: probably free."""
    value = value + HIT if beam_ends_here else value - MISS
    return max(-4.0, min(4.0, value))


def draw_map(poses, scans):
    """Starts with an empty map and puts in every scan at the pose where the robot made it."""
    grid = {}
    for pose, scan in zip(poses, scans):
        guard.add_scan(grid, pose, scan, update)
    return grid


guard = Guard(CELL, VISITOR, SEED)
pose = guard.start                          # the start is the only pose that the robot knows
poses, scans, grid = [], [], {}
driven, closed = 0.0, False

while guard.drive(0.25):                    # one step of 25 cm, then look
    scan = guard.laser()                    # points around the robot
    motion = guard.wheels()                 # the first guess: how far did we move?
    if MATCH and scans:
        motion = match(scan, scans[-1], motion)             # slide the scan onto the last one
    pose = compose(pose, motion)
    poses.append(pose)
    scans.append(scan)
    driven += distance(motion)
    guard.add_scan(grid, pose, scan, update)

    if CLOSE_LOOP and not closed and driven > 12 and distance(pose, poses[0]) < 1.2:
        panel.show(**guard.news(pose, grid))                # the error just before the repair
        guard.show(grid, poses, "I know this place")
        guess = relative(poses[0], pose)                    # where am I, seen from the first pose?
        seen = match(scan, scans[0], guess, reach=1.5)      # the two scans know it better
        poses = share_the_error(poses, compose(poses[0], seen))
        pose = poses[-1]
        grid = draw_map(poses, scans)                       # all scans again, at better places
        closed = True
    guard.show(grid, poses)
    panel.show(**guard.news(pose, grid))

draw_map_on_panel(grid, CELL)
panel.result(closed="yes" if closed else "no", **report(grid, poses, guard.truth, CELL))
save(grid, CELL)
