"""The long corridor. A cart without wheel sensors measures its way only by comparing laser scans: laser odometry."""
from panel_setup import draw_building, draw_points, panel
from tools import Cart, Reference, average_gap, best_move, compose, move_points, relative

REFERENCE = "last scan"   # compare with the "last scan", or with the "map": selected points of all scans so far
GUESS = "none"            # first guess for the movement: "none", "same as before" or "wheels"
MAX_DIST = 0.6            # metres: points that are farther apart are no pair
EVERY = 1                 # use every scan, or only every 2nd, 3rd, ...
PILLARS = False           # five pillars in the long corridor
ROUNDS = 20               # how often to repeat "pair and move"; with 0 the first guess is the result
SEED = 2                  # another number: other random errors of laser and wheels
panel.use(globals())      # the control panel in the browser may replace the values above


def icp(scan, reference, pose):
    """Iterative closest point. `pose` is the first guess, the result is a better pose."""
    for _ in range(ROUNDS):
        pairs = []
        for p in move_points(scan, pose):                   # where would the points of the scan lie?
            q = reference.nearest(p, MAX_DIST)              # the closest known point
            if q:
                pairs.append((p, q))
        if len(pairs) < 10:
            break
        step = best_move(pairs)                             # the turn and the slide that bring the pairs together
        pose = compose(step, pose)
        if abs(step[0]) + abs(step[1]) + abs(step[2]) < 1e-4:
            break
    return pose


cart = Cart(PILLARS, EVERY, SEED)
draw_building(PILLARS)
pose = cart.start                                           # the start is the only pose that the cart knows
poses, motion = [pose], (0.0, 0.0, 0.0)
points = move_points(cart.laser(), pose)
reference = Reference(points)
cart.show(points, pose)

while cart.drive():                                         # for 0.4 seconds, or EVERY times as long
    guesses = {"none": (0.0, 0.0, 0.0), "same as before": motion, "wheels": cart.wheels()}
    scan = cart.laser()                                     # points around the cart
    new = icp(scan, reference, compose(pose, guesses[GUESS]))
    motion, pose = relative(pose, new), new
    poses.append(pose)
    points = move_points(scan, pose)
    gap = average_gap(points, reference, MAX_DIST)          # how well do the pairs fit?
    if REFERENCE == "map":
        reference.add(points)
    else:
        reference = Reference(points)
    cart.show(points, pose)
    panel.show(**cart.news(pose, gap))

draw_points(cart.drawn, PILLARS)
panel.result(**cart.report(poses))
