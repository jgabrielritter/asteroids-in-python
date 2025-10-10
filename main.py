from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import pygame


def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # --- Create sprite groups ---
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    # --- Assign containers to classes ---
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable  # Only updated, not drawn directly

    # --- Create objects ---
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # --- Game loop ---
    while True:
        # --- Event handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # --- Fill background ---
        screen.fill("black")

        # --- Update objects ---
        updatable.update(dt)

        # --- Draw objects ---
        for obj in drawable:
            obj.draw(screen)

        # --- Refresh display ---
        pygame.display.flip()

        # --- Maintain 60 FPS ---
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
