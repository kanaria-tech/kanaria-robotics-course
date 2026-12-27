"""The program of slide 55, exactly as printed, and the rule that the README of the exercise proposes, both with a test.    python3 C8/C8_code_on_slides.py"""

PROGRAM = '''
LOOK, WRONG, ASK = 10, 600, 90
b = [4**k / (4**k + 1) for k in range(-20, 21)]
stop = [min(WRONG * min(p, 1 - p), ASK) for p in b]
V = stop[:]                # price from here on

for round in range(100):
    for i in range(1, 40):
        yes = 0.8 * b[i] + 0.2 * (1 - b[i])
        look = LOOK + yes * V[i+1] + (1-yes) * V[i-1]
        V[i] = min(stop[i], look)

print(V[20])               # lead 0: 57.69
'''

MY_RULE = '''
def my_rule(belief, looks):
    wrong = min(belief, 1 - belief) * PRICE_WRONG
    if wrong > PRICE_LOOK:
        return "look"
    return "right" if belief > 0.5 else "left"
'''

if __name__ == '__main__':
    import os
    import sys
    sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
    ns = {}
    exec(PROGRAM, ns)
    V, stop, b = ns['V'], ns['stop'], ns['b']
    looks = [k for k in range(-20, 21) if V[k + 20] < stop[k + 20] - 1e-9]
    print('looks at the leads', looks, '| ask is the cheapest end at', [k for k in range(-20, 21) if stop[k + 20] == 90])
    from C8_model import Best, follow
    print('exact model:', round(Best().V[0], 2) if hasattr(Best().V, '__getitem__') else Best().V)
    for limit in (300, 90, 60):
        exec(PROGRAM.replace('ASK = 10, 600, 90', f'ASK = 10, 600, {limit}'), ns)
    for eye in (0.80, 0.60):
        ns = dict(PRICE_WRONG=600, PRICE_LOOK=10)
        exec(MY_RULE, ns)
        r = follow(ns['my_rule'], eye=eye)
        print('my_rule, camera', eye, 'price', round(r['price'], 1), 'looks', round(r['looks'], 2), 'wrong', round(100 * r['wrong'], 2))
