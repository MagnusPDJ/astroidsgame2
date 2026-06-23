import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    # Introduction print statements
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Initialize pygame
    pygame.init()

    # Set up the clock for managing the frame rate
    clock: pygame.time.Clock = pygame.time.Clock()
    dt: float = 0.0

    # Create the screen
    screen: pygame.Surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Create object container (happens before objects are created)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    
    # Create the player object
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Create the asteroid field
    asteroid_field = AsteroidField()

    while True:
        # logging the state of the game for debugging
        log_state()

        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update the objects in the game
        for object in updatable:
            object.update(dt)

        # Check for collisions
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            
        # Screen clearing, drawing and flipping
        screen.fill("black")
        for object in drawable:
            object.draw(screen)
        pygame.display.flip()

        # Calculate delta time in seconds
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
