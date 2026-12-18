
import math


class HorizontalMotion:
    """
    Horizontal motion model with:
    - Driving force
    - Surface resistance
    - Quadratic air resistance
    - Semi-Implicit Euler integration
    """

    def __init__(
        self,
        mass,
        force,
        cr,
        rho,
        cd,
        area,
        gravity=9.81
    ):
        self.mass = mass
        self.force = force
        self.cr = cr
        self.rho = rho
        self.cd = cd
        self.area = area
        self.gravity = gravity

        self._validate_parameters()
        self.calculate_parameters()
        self.reset()

    def _validate_parameters(self):
        if self.mass <= 0:
            raise ValueError("Mass must be greater than zero.")

        if self.force < 0:
            raise ValueError("Force cannot be negative.")

        if self.cr < 0:
            raise ValueError("Resistance coefficient cannot be negative.")

        if self.rho < 0 or self.cd < 0 or self.area < 0:
            raise ValueError("Drag parameters cannot be negative.")

        if self.gravity <= 0:
            raise ValueError("Gravity must be greater than zero.")

    def calculate_parameters(self):
        # Acceleration caused by driving force
        # and surface resistance
        self.a0 = (
            self.force / self.mass
            - self.cr * self.gravity
        )

        # Quadratic drag coefficient
        self.b = (
            self.rho * self.cd * self.area
            / (2 * self.mass)
        )

    def update(self, dt):
        """
        Update motion using Semi-Implicit Euler.
        """

        if dt <= 0:
            raise ValueError("Time step must be positive.")

        # Object at rest and driving force
        # cannot overcome surface resistance
        if self.velocity <= 0 and self.a0 <= 0:
            self.velocity = 0.0
            self.acceleration = 0.0
            return

        # Calculate acceleration
        self.acceleration = (
            self.a0 - self.b * self.velocity**2
        )

        # Update velocity first
        new_velocity = (
            self.velocity + self.acceleration * dt
        )

        # Prevent backward movement
        self.velocity = max(0.0, new_velocity)

        # Update position using new velocity
        self.position += self.velocity * dt

        # Update simulation time
        self.time += dt

    def analytic_state(self, t):
        """
        Analytical solution for constant driving force,
        constant surface resistance, quadratic drag,
        and initial velocity equal to zero.

        Returns:
            position, velocity, acceleration
        """

        if t < 0:
            raise ValueError("Time cannot be negative.")

        # No motion from rest
        if self.a0 <= 0:
            return 0.0, 0.0, 0.0

        # No air resistance
        if self.b == 0:
            velocity = self.a0 * t
            position = 0.5 * self.a0 * t**2
            acceleration = self.a0

            return position, velocity, acceleration

        k = math.sqrt(self.a0 * self.b)
        z = k * t

        velocity = (
            math.sqrt(self.a0 / self.b)
            * math.tanh(z)
        )

        # Numerically stable log(cosh(z))
        abs_z = abs(z)

        log_cosh = (
            abs_z
            + math.log1p(math.exp(-2 * abs_z))
            - math.log(2)
        )

        position = log_cosh / self.b

        acceleration = (
            self.a0 - self.b * velocity**2
        )

        return position, velocity, acceleration

    def reset(self):
        """Reset simulation to initial conditions."""

        self.time = 0.0
        self.position = 0.0
        self.velocity = 0.0

        self.acceleration = max(0.0, self.a0)
