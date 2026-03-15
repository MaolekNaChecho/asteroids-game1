import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from asteroidfield import AsteroidField
from asteroid import Asteroid
from player import Player
from shot import Shot


def main():
    pygame.init()




    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (updatable, asteroids)
    Player.containers = (updatable,)
    Shot.containers = (updatable, shots)
    

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
      for event in pygame.event.get():
          if event.type == pygame.QUIT:
             pygame.quit()
             return

      dt = clock.tick(60) / 1000

      
      for obj in updatable:
          obj.update(dt)

      for asteroid in asteroids:
          if asteroid.collides_with(player):
             log_event("player_hit")
             print("Game Over")
             sys.exit()
     
          for shot in shots:
              if asteroid.collides_with(shot):
                 log_event("asteroid_shot")
                 asteroid.split()
                 shot.kill()

      screen.fill("black")

      for obj in drawable:
          obj.draw(screen)

      for asteroid in asteroids:
          asteroid.draw(screen)

      for shot in shots:
          shot.draw(screen)

      player.draw(screen)

      log_state()

      pygame.display.flip()

    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
