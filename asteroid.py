import pygame
import random

from circleshape import CircleShape

from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x=x,y=y,radius=radius)

    def draw(self, surface):
        pygame.draw.circle(
            surface=surface,
            color="white",
            center=self.position,
            radius=self.radius
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            angle = random.uniform(20,50)
            r = self.radius - ASTEROID_MIN_RADIUS
            a1 = Asteroid(self.position[0], self.position[1], r)
            a2 = Asteroid(self.position[0], self.position[1], r)
            a1.velocity = self.velocity.rotate(-angle) * 1.2
            a2.velocity = self.velocity.rotate(angle) * 1.2

