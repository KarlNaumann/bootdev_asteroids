import pygame

import circleshape
from shot import Shot

from constants import PLAYER_RADIUS, PLAYER_SPEED, PLAYER_TURN_SPEED, PLAYER_SHOT_SPEED, PLAYER_SHOT_COOLDOWN

class Player(circleshape.CircleShape):
    def __init__(self, x, y):
        super().__init__(x=x,y=y, radius=PLAYER_RADIUS)
        self.rotation = 0
        self.rate_limit = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def draw(self, screen):
        pygame.draw.polygon(screen, color="white", points=self.triangle(), width=2)

    def shoot(self, dt):
        shot = Shot(x=self.position[0], y=self.position[1])
        direction = pygame.Vector2(0,1).rotate(self.rotation)
        shot.velocity = direction * PLAYER_SHOT_SPEED
        self.rate_limit = PLAYER_SHOT_COOLDOWN


    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.rate_limit -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE] and self.rate_limit<=0:
            self.shoot(dt)
