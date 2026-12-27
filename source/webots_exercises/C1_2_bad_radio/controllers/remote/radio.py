"""A radio link that loses packets, with the two ways of ROS 2 to live with it."""
import random
from collections import deque

RESEND_AFTER = 0.10            # seconds without an answer until a reliable sender tries again


class Link:
    """One direction of the radio. Everything that is sent in this direction shares the same 250 kB per second."""

    def __init__(self, loss, kilobytes_per_second, seed=1):
        self.loss, self.rate, self.random = loss, 1000.0 * kilobytes_per_second, random.Random(seed)
        self.free_at = 0.0
        self.sent = self.lost = 0

    def packet(self, now, size):
        """Send one packet. Returns its arrival time, or None if it is lost."""
        self.free_at = max(self.free_at, now) + size / self.rate
        self.sent += 1
        if self.random.random() < self.loss:
            self.lost += 1
            return None
        return self.free_at + 0.005


class Channel:
    """A topic that crosses the link, with its quality of service."""

    def __init__(self, link, reliability, depth, size):
        self.link, self.reliable, self.depth, self.size = link, reliability == "reliable", depth, size
        self.queue = deque()             # waiting for their turn (oldest first)
        self.flying = None               # [message, arrival time or None, time of the next try]
        self.arrived = deque()

    def publish(self, now, message):
        if self.reliable:
            self.queue.append(message)
            while len(self.queue) > self.depth:
                self.queue.popleft()     # history "keep last": the oldest one is dropped
        else:
            when = self.link.packet(now, self.size)
            if when is not None:
                self.arrived.append((when, message))

    def work(self, now):
        """Reliable: one message after the other, each one repeated until it has arrived."""
        while self.reliable:
            if self.flying is None:
                if not self.queue:
                    return
                self.flying = [self.queue.popleft(), None, now]
            message, when, retry = self.flying
            if when is None and now >= retry - 1e-9:
                when = self.link.packet(now, self.size)
                self.flying[1:] = [when, now + RESEND_AFTER]
            if when is None or now < when:
                return
            self.arrived.append((when, message))
            self.flying = None

    def take(self, now):
        """The newest message that has arrived, or None."""
        self.work(now)
        newest = None
        while self.arrived and self.arrived[0][0] <= now:
            newest = self.arrived.popleft()[1]
        return newest
