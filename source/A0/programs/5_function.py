from math import cos, sin, radians

def pencil(q1, q2):
    x = 20 * cos(radians(q1))
    y = 20 * sin(radians(q1))
    x = x + 15 * cos(radians(q1 + q2))
    y = y + 15 * sin(radians(q1 + q2))
    return x, y

print(pencil(0, 90))     # (20.0, 15.0)

x, y = pencil(90, -90)   # a turned shoulder
print(round(x, 1), round(y, 1))   # 15.0 20.0
