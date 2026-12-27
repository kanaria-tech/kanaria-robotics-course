"""Takes the place of Webots, because this exercise has no simulated world. You do not need to change this file.

The control panel of the course talks to a robot in Webots. Here the "robot" is an ordinary Python program. start.py starts it
and passes the messages on to the page in the browser.

(For the course team: the master copy is source/webots_exercises/_panel/without_webots/controller.py. Change it there.)
"""
import atexit
import json
import os
import queue
import signal
import subprocess
import sys
import threading
import time

MARK = "\x1e"                                 # a line that begins with it is a message for start.py, not a text to read
HERE = os.path.dirname(os.path.realpath(__file__))
EXERCISE = os.path.dirname(os.path.dirname(HERE))

if "WEBOTS_INSTANCE_PATH" not in os.environ:  # somebody has started the program itself: that is fine, too
    sys.exit(subprocess.call([sys.executable, os.path.join(EXERCISE, "start.py")]))


def tell(kind, text=""):
    sys.stdout.write(f"{MARK}{kind}:{text}\n")
    sys.stdout.flush()


class Field:
    def getSFString(self):
        return "course_panel"


class Node:
    def getField(self, name):
        return Field()


class Robot:
    """pace: seconds for one step, so that you can watch. The program may change it. "Fast" does not wait.
    keep: the last message of the program for a card of its own on the page. A page that is opened later gets it."""
    created, pace = None, 0.05

    def __init__(self):
        Robot.created, self.time, self.keep = self, 0.0, ""
        self.over = not threading.main_thread().is_alive()    # true if the program stopped with an error before it made a robot
        self.once = os.environ.get("COURSE_ONCE") == "1"
        self.next, self.mode, self.mail = time.time(), 1, queue.Queue()
        atexit.register(lambda: setattr(self, "over", True))
        if not self.once:
            signal.signal(signal.SIGINT, signal.SIG_IGN)      # start.py ends this program
            threading.Thread(target=self._listen, daemon=True).start()

    def _listen(self):
        for text in sys.stdin:
            self.mail.put(text.rstrip("\n"))
        os._exit(0)                           # start.py has gone

    def step(self, steps=1):
        if self.once:
            if self.over:
                return -1
        elif self.mode != 2:
            self.next = max(time.time(), self.next + self.pace)
            time.sleep(max(0.0, self.next - time.time()))
        self.time += steps
        return 0

    def getTime(self):
        return self.time

    def getBasicTimeStep(self):
        return 1

    def getSupervisor(self):
        return True

    def getWorldPath(self):
        return os.path.basename(HERE)

    def wwiSendText(self, text):
        if self.once:
            return
        tell("robot", text)
        if self.keep and json.loads(text).get("t") == "setup":
            tell("robot", self.keep)

    def wwiReceiveText(self):
        try:
            return self.mail.get_nowait()
        except queue.Empty:
            return None


class Supervisor(Robot):
    def getSelf(self):
        return Node()

    def worldReload(self):
        tell("restart")
        os._exit(0)

    simulationReset = worldReload             # a new start of the program is the only kind of restart here
    simulation_mode = property(lambda self: self.mode, lambda self, new: setattr(self, "mode", new))
