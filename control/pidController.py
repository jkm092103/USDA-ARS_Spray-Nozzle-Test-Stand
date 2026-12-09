
class PIDController:
    """
    Outer-loop pressure controller.

    Error: PSI
    Output: volts
    """

    def __init__(
        self,
        kp,
        ki,
        kd,
        out_min=0.0,
        out_max=10.0,
        integral_limit=20.0,
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.out_min = out_min
        self.out_max = out_max
        self.integral_limit = integral_limit

        self.integral = 0.0
        self.prev_measurement = None

    def reset(self):
        self.integral = 0.0
        self.prev_measurement = None

    def update(self, setpoint, process_value, dt, feedforward):
        if dt <= 0:
            return max(self.out_min, min(self.out_max, feedforward))

        error = setpoint - process_value

        # Derivative on measurement avoids derivative kick
        # when the setpoint changes.
        if self.prev_measurement is None:
            derivative = 0.0
        else:
            derivative = -(process_value - self.prev_measurement) / dt

        candidate_integral = self.integral + error * dt
        candidate_integral = max(
            -self.integral_limit,
            min(self.integral_limit, candidate_integral)
        )

        raw_output = (
            feedforward
            + self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )

        output = max(self.out_min, min(self.out_max, raw_output))

        # Conditional integration anti-windup:
        # only accept integral growth when it won't push
        # farther into output saturation.
        saturated_high = raw_output > self.out_max
        saturated_low = raw_output < self.out_min

        if not (
            (saturated_high and error > 0)
            or (saturated_low and error < 0)
        ):
            self.integral = candidate_integral

        self.prev_measurement = process_value

        return output
