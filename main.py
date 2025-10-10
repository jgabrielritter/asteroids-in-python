from constants import *
from player import Player
import pygame


def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # --- Create groups ---
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # --- Set groups as containers for Player ---
    Player.containers = (updatable, drawable)

    # --- Create player instance ---
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # --- Game loop ---
    while True:
        # --- Handle events ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # --- Fill background ---
        screen.fill("black")

        # --- Update all updatables ---
        updatable.update(dt)

        # --- Draw all drawables ---
        for obj in drawable:
            obj.draw(screen)

        # --- Refresh display ---
        pygame.display.flip()

        # --- Maintain 60 FPS ---
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
