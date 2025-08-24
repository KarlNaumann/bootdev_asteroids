import pygame

from circleshape import CircleShape

from constants import SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y, radius=SHOT_RADIUS):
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
