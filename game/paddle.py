import pygame

class Paddle:
    """Represents a player or AI paddle in the game."""
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = 7

    def move(self, dy, screen_height):
        """Moves the paddle vertically and keeps it within the screen bounds."""
        self.y += dy
        # Prevent the paddle from moving off-screen
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        """Returns the paddle's Rect object for collision detection and drawing."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def auto_track(self, ball, screen_height):
        """AI logic to automatically track the ball's vertical position."""
        # Center of the paddle
        paddle_center = self.y + self.height / 2
        # Center of the ball
        ball_center = ball.y + ball.height / 2

        # A small dead zone to prevent the paddle from jittering when aligned
        if abs(paddle_center - ball_center) > 5:
            if ball_center < paddle_center:
                self.move(-self.speed, screen_height)
            elif ball_center > paddle_center:
                self.move(self.speed, screen_height)

