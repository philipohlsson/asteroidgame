import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
import sys




def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create empty groups before the game loop starts:
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Import Player after pygame.init()
    from player import Player
    from asteroid import Asteroid
    from asteroidfield import AsteroidField
    from shot import Shot

    # Add Player class to the updatable and drawable groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    
    

    # ----------------------------------------
    # NEW: Create the player and add to groups
    # ----------------------------------------
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        


        # Update all updatable objects
        for obj in updatable:
            obj.update(dt)

        # Add asteroid hits
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        
        # Update all drawable objects
        # print("Drawable count:", len(drawable)) # DEBUG
        for obj in drawable:
            obj.draw(screen)
       
       
       
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        #print(dt)

if __name__ == "__main__":
    main()
