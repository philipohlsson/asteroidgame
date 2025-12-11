from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # print("Asteroid added to groups:", self.groups()) # DEBUG

    def draw(self, surface):
        pygame.draw.circle(
            surface,
            "white",
            (int(self.position.x), int(self.position.y)),  # center
            int(self.radius),                               # radius
            LINE_WIDTH                                       # line width from constants
        )

    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        angle = random.uniform(20, 50)

        # Two new velocities
        vel1 = self.velocity.rotate(angle)
        vel2 = self.velocity.rotate(-angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        # Create new asteroids
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = vel1 * 1.2

        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = vel2 * 1.2


