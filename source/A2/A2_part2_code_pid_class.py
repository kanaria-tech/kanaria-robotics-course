class PID:
    def __init__(self, kp, ki, kd, limit, tf=0.005):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.limit, self.tf = limit, tf
        self.sum = self.speed = 0.0
        self.old = None

    def step(self, target, measured, dt):
        if self.old is None:
            self.old = measured
        error = target - measured
        raw = (measured - self.old) / dt    # speed
        self.old = measured
        self.speed += dt/(dt+self.tf)*(raw-self.speed)
        u = (self.kp*error + self.ki*self.sum
             - self.kd*self.speed)
        if abs(u) < self.limit:             # no windup
            self.sum += error * dt
        return max(-self.limit, min(self.limit, u))
