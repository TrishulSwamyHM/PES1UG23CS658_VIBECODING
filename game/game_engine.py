import pygame
import os # NEW: Import the os module for handling file paths
from .paddle import Paddle
from .ball import Ball

# Constants
WHITE = (255, 255, 255)

class GameEngine:
    """Manages all game objects, logic, and rendering."""
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        # --- Initialize the mixer and load sounds with robust paths ---
        pygame.mixer.init()
        try:
            # NEW: Build robust file paths that work anywhere
            script_dir = os.path.dirname(__file__) # Gets the directory of this file (game/)
            self.hit_sound = pygame.mixer.Sound(os.path.join(script_dir, "paddle_hit.wav"))
            self.wall_sound = pygame.mixer.Sound(os.path.join(script_dir, "wall_bounce.wav"))
            self.score_sound = pygame.mixer.Sound(os.path.join(script_dir, "score.wav")) 
        except pygame.error as e:
            print(f"Error loading sound files: {e}")
            # Create dummy sound objects if files are missing so the game doesn't crash
            self.hit_sound = pygame.mixer.Sound(buffer=b'')
            self.wall_sound = pygame.mixer.Sound(buffer=b'')
            self.score_sound = pygame.mixer.Sound(buffer=b'')

        # --- Game Objects ---
        # Pass the sounds to the Ball object
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height, self.hit_sound, self.wall_sound)

        # Game State
        self.player_score = 0
        self.ai_score = 0

        # Fonts for displaying text
        self.font = pygame.font.SysFont("Arial", 30)
        self.menu_font = pygame.font.SysFont("Arial", 40)

    def handle_input(self):
        """Handles player movement based on keyboard input."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        """Updates the positions of the ball and AI paddle."""
        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        # Check for scoring and play sound
        if self.ball.x <= 0:
            self.ai_score += 1
            self.score_sound.play() # Play score sound
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.score_sound.play() # Play score sound
            self.ball.reset()
        
        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        """Draws all game objects and scores onto the screen."""
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

    def check_game_over(self, screen, winning_score):
        """Checks if a player has reached the winning score."""
        winner = None
        if self.player_score >= winning_score:
            winner = "Player Wins!"
        elif self.ai_score >= winning_score:
            winner = "AI Wins!"

        if winner:
            text = self.font.render(winner, True, WHITE)
            text_rect = text.get_rect(center=(self.width // 2, self.height // 2 - 50))
            
            screen.blit(text, text_rect)
            pygame.display.flip()
            
            pygame.time.delay(2000)
            return True
        
        return False

    def reset_game(self):
        """Resets scores and object positions for a new game."""
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.player.y = self.height // 2 - 50
        self.ai.y = self.height // 2 - 50

    def display_menu(self, screen, title="Ping Pong"):
        """Displays the main menu or game over screen with options."""
        screen.fill((0, 0, 0))
        
        title_text = self.menu_font.render(title, True, WHITE)
        title_rect = title_text.get_rect(center=(self.width // 2, self.height // 4))
        screen.blit(title_text, title_rect)

        options = [
            "Press [3] for Best of 3",
            "Press [5] for Best of 5",
            "Press [7] for Best of 7",
            "Press [ESC] to Exit"
        ]
        
        for i, option in enumerate(options):
            option_text = self.font.render(option, True, WHITE)
            option_rect = option_text.get_rect(center=(self.width // 2, self.height / 2 + i * 40))
            screen.blit(option_text, option_rect)

