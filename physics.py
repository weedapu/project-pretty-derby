import math


class HorizontalMotion:

    def __init__(
        self, mass, force, cr, rho, cd, area
    ):

        self.mass = mass
        self.force = force
        self.cr = cr

        self.rho = rho
        self.cd = cd
        self.area = area

        self.time = 0.0
        self.position = 0.0
        self.velocity = 0.0
        self.acceleration = 0.0

        self.calculate_parameters()

    def calculate_parameters(self):

        g = 9.81

        self.a0 = (
            self.force / self.mass
            - self.cr * g
        )

        self.b = (
            self.rho * self.cd * self.area
            / (2 * self.mass)
        )

        if self.a0 <= 0 or self.b <= 0:
            raise ValueError(
                "Parameter harus menghasilkan a0 > 0 dan b > 0"
            )

    def update(self, dt):

        self.time += dt

        k = math.sqrt(self.a0 * self.b)

        # Posisi analitik
        self.position = (
            math.log(math.cosh(k * self.time))
            / self.b
        )

        # Kecepatan analitik
        self.velocity = (
            math.sqrt(self.a0 / self.b)
            * math.tanh(k * self.time)
        )

        # Percepatan
        self.acceleration = (
            self.a0 - self.b * self.velocity**2
        )

    def reset(self):

        self.time = 0.0
        self.position = 0.0
        self.velocity = 0.0
        self.acceleration = self.a0
