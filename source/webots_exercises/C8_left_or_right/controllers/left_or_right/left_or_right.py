"""A guard robot has to bring a box to the west wing of the museum. It stands in the north hall or in the south hall,
and both look the same to it. It faces the wall of the office: from the north hall the west wing is on the right,
from the south hall on the left. When is the robot sure enough to go?"""
from controller import Supervisor
from panel_setup import panel
from tools import MOST, Museum, best_rule, steady

RULE = "limit"          # "limit": go when sure enough. "best": calculated from the prices, for independent looks. "mine": your own function below
SURE = 0.90             # rule "limit": go when the belief in one hall is at least this
MOST_LOOKS = 20         # rule "limit": after so many looks it stops looking
EYE = 0.80              # chance that a look names the right exhibit (0.5 is a coin)
START = 0.50            # chance that the robot stands in the north hall. This is also its belief before the first look
NEW_PLACE = True        # True: before each look the robot moves a little. False: it stands still, and one mistake can repeat itself
PRICE_LOOK = 10         # seconds
PRICE_WRONG = 600       # seconds: the east wing sets off the alarm, and the guard has to come
PRICE_ASK = 90          # seconds until the guard has looked at the picture and answered. None: nobody is there
PRICE_LEAVE = 240       # seconds: give up, and a person carries the box in the morning
LUCK = 1                # another number: another evening in the museum. The average of the 10,000 evenings stays the same
panel.use(globals())    # the control panel in the browser may replace the numbers above


def new_belief(belief, answer):
    """The rule of Bayes. belief: chance of the north hall before the look. answer: "statue" or "vase"."""
    if_north = EYE if answer == "statue" else 1 - EYE       # the statue stands in the north hall
    if_south = 1 - if_north
    return if_north * belief / (if_north * belief + if_south * (1 - belief))


def limit(belief, looks):
    """Go as soon as one hall is sure enough."""
    if max(belief, 1 - belief) >= SURE - 1e-9:              # 1e-9: the rounding errors of the computer must not decide
        return "right" if belief >= 0.5 else "left"
    if looks < MOST_LOOKS:
        return "look"
    return "leave" if PRICE_ASK is None else "ask"


def my_rule(belief, looks):
    """Your own rule. Answer "look", "right", "left", "ask" or "leave". This one goes at once, and that is expensive.
    The same belief and the same number of looks must always get the same answer."""
    return "right" if belief >= 0.5 else "left"


prices = {"look": PRICE_LOOK, "wrong": PRICE_WRONG, "ask": PRICE_ASK, "leave": PRICE_LEAVE}
best = best_rule(EYE, START, prices)
rule = steady({"limit": limit, "best": best, "mine": my_rule}[RULE])
museum = Museum(Supervisor(), panel, EYE, START, NEW_PLACE, prices, LUCK)

belief, looks = START, 0
museum.show(rule, belief, looks)
action = rule(belief, looks)
while action == "look" and looks < MOST:                    # no rule may look more than 200 times
    answer = museum.look()                                  # "statue" or "vase", sometimes the wrong one
    belief, looks = new_belief(belief, answer), looks + 1
    museum.show(rule, belief, looks, answer)
    action = rule(belief, looks)
museum.do(action)

panel.result(**museum.report(rule, new_belief, best))
