from circleshape import CircleShape
import pygame
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle1 = random.uniform(20,50)
            velocity1 = self.velocity.rotate(angle1)
            velocity2 = self.velocity.rotate(-angle1)
            new_asteroid1_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid2_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position.x, self.position.y, new_asteroid1_radius)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_asteroid2_radius)
            new_asteroid1.velocity = velocity1*1.2
            new_asteroid2.velocity = velocity2*1.2


