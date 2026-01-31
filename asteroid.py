import pygame
from circleshape import CircleShape
from constants import (LINE_WIDTH, 
                       ASTEROID_KINDS, 
                       ASTEROID_SPAWN_RATE_SECONDS, 
                       ASTEROID_MIN_RADIUS, 
                       ASTEROID_MAX_RADIUS)

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += dt * self.velocity
    
