import pygame
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x: int, y: int, radius: int):
        super().__init__(x, y, radius)
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen, color=(255,255,255),center=self.position, width=self.radius, radius=2)

    def update(self, dt):
        self.position += self.velocity * dt
