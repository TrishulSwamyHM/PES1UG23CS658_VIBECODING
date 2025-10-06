import pygame
import random

class Ball:
    # Accept sound objects in the constructor
    def __init__(self, x, y, width, height, screen_width, screen_height, hit_sound, wall_sound):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

        # Store the sound objects
        self.hit_sound = hit_sound
        self.wall_sound = wall_sound

    def move(self):
        """Moves the ball and handles wall collisions."""
        # Move the ball based on its velocity
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom walls and play sound
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            self.wall_sound.play() # Play wall bounce sound

    def check_collision(self, player, ai):
        """Checks for and handles collisions with the paddles."""
        ball_rect = self.rect()
        # Check for collision with the player's paddle
        if ball_rect.colliderect(player.rect()):
            self.x = player.x + player.width  # prevent ball from getting stuck
            self.velocity_x *= -1
            self.hit_sound.play() # Play paddle hit sound
        # Check for collision with the AI's paddle
        elif ball_rect.colliderect(ai.rect()):
            self.x = ai.x - self.width  # prevent ball from getting stuck
            self.velocity_x *= -1
            self.hit_sound.play() # Play paddle hit sound

    def reset(self):
        """Resets the ball to the center after a point is scored."""
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        """Returns the ball's Rect object for collision detection and drawing."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

