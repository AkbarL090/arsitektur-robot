from pid import PID


def test_output_saturated():
    pid = PID(10, 0, 0, -1, 1)
    assert pid.update(100, 0, 0.01) == 1.0


def test_anti_windup_limits_integral():
    pid = PID(0, 1, 0, -1, 1, integral_limit=0.5)
    for _ in range(1000):
        pid.update(100, 0, 0.01)
    assert abs(pid.integral) <= 0.5
