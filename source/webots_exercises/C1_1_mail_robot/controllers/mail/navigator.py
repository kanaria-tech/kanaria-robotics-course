"""The navigator: reads /scan and /odom, publishes /cmd_vel. replay.py uses the same file without Webots."""
import tinyros as ros


class Navigator(ros.Node):
    """Drives along the corridor, turns left at the corner, stops before an obstacle. One command for each scan that it reads."""

    def __init__(self, executor, stop_at, speed):
        super().__init__("navigator", executor)
        self.stop_at, self.speed = stop_at, speed
        self.x = self.theta = 0.0
        self.commands = self.create_publisher("/cmd_vel")
        self.create_subscription("/odom", self.on_odom)
        self.create_subscription("/scan", self.on_scan)

    def on_odom(self, odom):
        self.x, self.theta = odom["x"], odom["theta"]

    def on_scan(self, scan):
        ahead = min(scan["ranges"][170:190])          # the shortest of the 20 beams around straight ahead (360 from left to right)
        if self.x > 4.2 and self.theta < 1.52:        # behind the corner: turn left, up to 90 degrees = 1.571 rad. No check here
            command = {"v": 0.0, "w": min(1.5, 4 * (1.571 - self.theta))}
        elif ahead < self.stop_at:                    # nothing beside or behind the robot is checked
            command = {"v": 0.0, "w": 0.0}
        else:
            command = {"v": self.speed, "w": 0.0}
        self.commands.publish(command)                # v in m/s forwards, w in rad/s to the left
