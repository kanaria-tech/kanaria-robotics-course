"""A behaviour tree library in about 100 lines. You can read all of it.

Every node has one method that matters: tick(). It answers "success", "failure" or "running".
"""


class Node:
    name, children = "", ()
    status, asked = None, False                    # only for the board: the last answer, and if it is from this tick

    def tick(self):
        self.status, self.asked = self.work(), True
        return self.status

    def halt(self):
        """Somebody more important took over. Forget where you were."""
        if self.status == "running":
            self.status = "stopped"
        for child in self.children:
            child.halt()


class Check(Node):
    """A question. It answers at once."""

    def __init__(self, question, *args):
        self.question, self.args = question, args
        self.name = " ".join(["is", question.__name__, *map(str, args)]) + " ?"

    def work(self):
        return "success" if self.question(*self.args) else "failure"


class Do(Node):
    """An action of the robot. It may need many ticks."""

    def __init__(self, action, *args):
        self.action, self.args = action, args
        self.name = " ".join([action.__name__, *map(str, args)])

    def work(self):
        return self.action(*self.args)


class Sequence(Node):
    """One after the other. The first failure ends it. Continues where it was."""
    stops_at, name = "failure", "Sequence"

    def __init__(self, *children):
        self.children, self.at = children, 0

    def work(self):
        while self.at < len(self.children):
            answer = self.children[self.at].tick()
            if answer == "running":
                return "running"
            if answer == self.stops_at:
                self.at = 0
                return answer
            self.at += 1
        self.at = 0
        return "failure" if self.stops_at == "success" else "success"

    def halt(self):
        super().halt()
        self.at = 0


class Fallback(Sequence):
    """Plan A, else plan B, else plan C. The first success ends it."""
    stops_at, name = "success", "Fallback"


class ReactiveSequence(Node):
    """Like Sequence, but it begins again on the left at every tick. It goes on to the next child only after "success".
    So the children on the left can interrupt the ones on the right."""
    name = "ReactiveSequence"

    def __init__(self, *children):
        self.children = children

    def work(self):
        for i, child in enumerate(self.children):
            answer = child.tick()
            if answer != "success":
                for later in self.children[i + 1:]:
                    later.halt()
                return answer
        return "success"


class Timeout(Node):
    """Patience has an end: after some seconds the answer is failure."""
    clock = None                                   # the robot sets this

    def __init__(self, seconds, child):
        self.seconds, self.children, self.since = seconds, (child,), None
        self.name = f"Timeout {seconds} s"

    def work(self):
        now = Timeout.clock()
        self.since = now if self.since is None else self.since
        answer = self.children[0].tick()
        if answer == "running" and now - self.since > self.seconds:
            self.children[0].halt()
            answer = "failure"
        if answer != "running":
            self.since = None
        return answer

    def halt(self):
        super().halt()
        self.since = None
