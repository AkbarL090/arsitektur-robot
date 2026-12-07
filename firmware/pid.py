class PID:
    def __init__(self, kp):
        self.kp = kp

    def update(self, setpoint, measured, dt):
        return self.kp * (setpoint - measured)
