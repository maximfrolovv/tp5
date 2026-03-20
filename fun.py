import arcade

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Moving Circle Arcade"
CIRCLE_RADIUS = 20
MOVEMENT_SPEED = 3

class MovingCircle(arcade.Window):
    def __init__(self):
        # Call the parent class constructor  
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        # Initialize circle's position and speed
        self.circle_x = SCREEN_WIDTH // 2
        self.circle_y = SCREEN_HEIGHT // 2
        self.change_x = MOVEMENT_SPEED
        self.change_y = 0  # We'll stick to horizontal movement for now

    def on_draw(self):
        """ Called whenever we need to draw the screen. """
        self.clear() # Clears the screen with the default background color (black)

        # Draw the circle at its current position
        arcade.draw_circle_filled(
            self.circle_x,
            self.circle_y,
            CIRCLE_RADIUS,
            arcade.color.BLUE
        )

    def on_update(self, delta_time):
        """ Movement and game logic goes here. """
        # Update the circle's position
        self.circle_x += self.change_x

        # Check for collisions with the screen boundaries and reverse direction if needed
        if self.circle_x < CIRCLE_RADIUS or self.circle_x > SCREEN_WIDTH - CIRCLE_RADIUS:
            self.change_x *= -1

def main():
    """ Main method """
    window = MovingCircle()
    arcade.run()

if __name__ == "__main__":
    main()
