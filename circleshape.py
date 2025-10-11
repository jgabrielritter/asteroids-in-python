import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self, getattr(self, "containers", []))
        self.position = pygame.Vector2(x, y)
        self.radius = 0
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen):
        # to be overridden
        pass

    def update(self, dt):
        self.position += self.velocity * dt

    def check_collision(self, other):
        return self.position.distance_to(other.position) <= self.radius + other.radius
