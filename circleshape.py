import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        super().__init__(self.containers)
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def collides_with(self, other):
        """Check if this CircleShape collides with another CircleShape."""
        distance = self.position.distance_to(other.position)
        return distance <= (self.radius + other.radius)
