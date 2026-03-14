import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_SPEED, PLAYER_TURN_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
      containers = ()
      def __init__(self, x, y):
          super().__init__(x, y, PLAYER_RADIUS)
          self.rotation = 0
          self.shot_cooldown = 0
          
          for group in Player.containers:
              group.add(self)

      def rotate(self, dt):
          self.rotation += PLAYER_TURN_SPEED * dt

      def move(self, dt):
          forward = pygame.Vector2(0, 1).rotate(self.rotation)
          movement = forward * PLAYER_SPEED * dt
          self.position += movement

      def update(self, dt):
          keys = pygame.key.get_pressed()

          if keys[pygame.K_a]:
              self.rotate(-dt)

          if keys[pygame.K_d]:
              self.rotate(dt)

          if keys[pygame.K_w]:
              self.move(dt)

          if self.shot_cooldown > 0:
              self.shot_cooldown -= dt

          if keys[pygame.K_SPACE] and self.shot_cooldown <= 0:
              self.shoot()
              self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

      # in the Player class
      def triangle(self):
          forward = pygame.Vector2(0, 1).rotate(self.rotation)
          right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
          a = self.position + forward * self.radius
          b = self.position - forward * self.radius - right
          c = self.position - forward * self.radius + right
          return [a, b, c]
     
      def draw(self, screen):
          pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

      def shoot(self):
          direction = pygame.Vector2(0, 1).rotate(self.rotation)
          direction = direction * PLAYER_SHOOT_SPEED
          Shot(self.position.x, self.position.y, direction)
