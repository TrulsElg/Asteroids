import sys

import pygame

from asteroidfield import AsteroidField
from asteroid import Asteroid
from constants import *
from player import Player, Shot

def main():
    print("Starting Asteroids!" )
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = updatable
    field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        pygame.Surface.fill(screen, color=(0, 0, 0))

        for obj in updatable:
            obj.update(dt)
        for obj in drawable:
            obj.draw(screen)
        for ast in asteroids:
            if not ast.alive():
                continue

            if ast.check_collision(player):
                print("Game Over!")
                sys.exit()

            for s in shots:
                if ast.check_collision(s):
                    s.kill()
                    ast.split()
                    break

        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
