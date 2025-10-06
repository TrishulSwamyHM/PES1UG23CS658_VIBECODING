import pygame
from game.game_engine import GameEngine

# Initialize pygame
pygame.init()

# Screen dimensions and setup
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors and Clock
BLACK = (0, 0, 0)
clock = pygame.time.Clock()
FPS = 60

# Create an instance of the game engine
engine = GameEngine(WIDTH, HEIGHT)

def main():
    """Main function to run the game loop."""
    app_running = True
    game_state = "MENU"
    winning_score = 0

    while app_running:
        # --- 1. Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                app_running = False

            # Handle keyboard input only when in the MENU state
            if game_state == "MENU" and event.type == pygame.KEYDOWN:
                # "Best of 3" means the first player to 2 points wins
                if event.key == pygame.K_3:
                    winning_score = 2
                    engine.reset_game()
                    game_state = "PLAYING"
                # "Best of 5" means the first player to 3 points wins
                elif event.key == pygame.K_5:
                    winning_score = 3
                    engine.reset_game()
                    game_state = "PLAYING"
                # "Best of 7" means the first player to 4 points wins
                elif event.key == pygame.K_7:
                    winning_score = 4
                    engine.reset_game()
                    game_state = "PLAYING"
                # Exit the game
                elif event.key == pygame.K_ESCAPE:
                    app_running = False

        # --- 2. Game Logic & Rendering ---
        if game_state == "PLAYING":
            SCREEN.fill(BLACK)
            engine.handle_input()
            engine.update()
            engine.render(SCREEN)

            # Check if a player has won. If so, return to the menu.
            if engine.check_game_over(SCREEN, winning_score):
                game_state = "MENU"

        elif game_state == "MENU":
            # Determine the title for the menu screen
            menu_title = "Game Over" if winning_score > 0 else "Ping Pong"
            engine.display_menu(SCREEN, title=menu_title)

        # --- 3. Update the Display ---
        pygame.display.flip()
        clock.tick(FPS)

    print("Exiting game...")

if __name__ == "__main__":
    main()
    pygame.quit()

