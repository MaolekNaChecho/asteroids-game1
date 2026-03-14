import pygame
from circleshape import CircleShape

class Shot(CircleShape):
      def __init__(self, x, y, direction):
          super().__init__(x, y, radius=2)
          self.velocity = direction

      def update(self, dt):
          self.position += self.velocity * dt

      def draw(self, screen):
          pygame.draw.circle(screen, "white", self.position, self.radius)




