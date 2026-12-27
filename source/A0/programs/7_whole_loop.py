from math import cos, sin, radians, hypot

def gap(q1, q2):
    x = 20 * cos(radians(q1)) + 15 * cos(radians(q1 + q2))
    y = 20 * sin(radians(q1)) + 15 * sin(radians(q1 + q2))
    return hypot(10 - x, 20 - y)      # target (10, 20)

q1, q2 = 0, 90                        # the first guess
for turn in range(101):
    far = gap(q1, q2)
    print(turn, round(far, 2))
    if far < 0.1 or turn == 100:      # close, or enough
        break                         # leave the loop
    slope1 = (gap(q1 + 1, q2) - gap(q1 - 1, q2)) / 2
    slope2 = (gap(q1, q2 + 1) - gap(q1, q2 - 1)) / 2
    q1 = q1 - 3 * far * slope1
    q2 = q2 - 3 * far * slope2
print(round(q1, 1), round(q2, 1))
