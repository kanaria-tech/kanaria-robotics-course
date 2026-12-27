"""A task planner in 60 lines. You can read all of it.

A state is a set of sentences that are true. An action needs some sentences, and changes some.
"""
import heapq


class Action:
    def __init__(self, name, needs, adds, removes=(), metres=0.0):
        self.name, self.needs, self.metres = name, frozenset(needs), metres
        self.adds, self.removes = frozenset(adds), frozenset(removes)

    def possible(self, state):
        return self.needs <= state

    def missing(self, state):
        return sorted(self.needs - state)

    def result(self, state):
        return (state - self.removes) | self.adds


def plan(start, goal, actions, cost="steps", hint=True):
    """Finds a cheapest list of actions from the start to a state in which all goals are true.

    cost : "steps"  every action costs 1
           "metres" every action costs 0.1, and walking also costs its distance
    hint : True  next comes the state with the smallest sum: price so far + number of missing goals (A*).
           False only the price so far counts (Dijkstra)
           With the hint, "cheapest" is certain only if no action makes two goals true at once. "put cup table" does
           it for the goal "cup at table", "hand empty": then the hint can be too high by one step.
    Returns (list of actions, number of states looked at). The list is None if there is no way.
    """
    start, goal = frozenset(start), frozenset(goal)
    price = (lambda a: 1.0) if cost == "steps" else (lambda a: a.metres + 0.1)
    least = min(price(a) for a in actions)
    guess = (lambda s: least * len(goal - s)) if hint else (lambda s: 0.0)
    queue, best, before, looked, n = [(guess(start), 0, start)], {start: 0.0}, {start: None}, 0, 0
    done = set()
    while queue:
        _, _, state = heapq.heappop(queue)
        if state in done:
            continue
        done.add(state)
        looked += 1
        if goal <= state:
            steps = []
            while before[state]:
                state, action = before[state]
                steps.append(action)
            return steps[::-1], looked
        for action in actions:
            if action.possible(state):
                new, g = action.result(state), best[state] + price(action)
                if g < best.get(new, 1e9) - 1e-9:
                    best[new], before[new] = g, (state, action)
                    n += 1
                    heapq.heappush(queue, (g + guess(new), n, new))
    return None, looked


def check(steps, state, goal):
    """Plays a plan in the head. Returns (True, state) or (False, what went wrong)."""
    state = frozenset(state)
    for i, action in enumerate(steps, 1):
        if not action.possible(state):
            return False, f"step {i}, {action.name}: not true: {', '.join(action.missing(state))}"
        state = action.result(state)
    if not frozenset(goal) <= state:
        return False, f"the goal is not reached: {', '.join(sorted(frozenset(goal) - state))}"
    return True, state
