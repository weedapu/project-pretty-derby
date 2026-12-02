
class HorizontalMotion:

    def __init__(self, mass, force, initial_position=0.0,
                 initial_velocity=0.0):

        self.mass = mass
        self.force = force

        self.position = initial_position
        self.velocity = initial_velocity
        self.acceleration = 0.0

        self.time = 0.0

    def update(self, dt):

        # Hukum II Newton
        self.acceleration = self.force / self.mass

        # Semi-implicit Euler
        self.velocity += self.acceleration * dt

        self.position += self.velocity * dt

        # Update waktu simulasi
        self.time += dt

    def reset(self):

        self.position = 0.0
        self.velocity = 0.0
        self.acceleration = 0.0
        self.time = 0.0
