import pygame
from constants import *

def main():
    pygame.init() # Initialize pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # Set screen size

    running = True      # Game loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0)) # Fill the screen with black

        pygame.display.flip() # Refresh the screen

    pygame.quit()  # Make it possible to exit



if __name__ == "__main__":
    main()
