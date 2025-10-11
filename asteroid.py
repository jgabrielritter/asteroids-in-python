import pygame
import random
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y)
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        super().update(dt)

    def split(self):
        # Remove the current asteroid
        self.kill()

        # Stop if this asteroid is already small
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # New radius for child asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Random angle for splitting
        random_angle = random.uniform(20, 50)

        # Create two new velocity vectors
        velocity1 = self.velocity.rotate(random_angle) * 1.2
        velocity2 = self.velocity.rotate(-random_angle) * 1.2

        # Spawn two new asteroids at the current position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = velocity1
        if hasattr(Asteroid, "containers"):
            for group in Asteroid.containers:
                group.add(asteroid1)

        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = velocity2
        if hasattr(Asteroid, "containers"):
            for group in Asteroid.containers:
                group.add(asteroid2)
