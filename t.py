import arcade
import arcade.color

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Arcade Sunset Simulation"
SUN_RADIUS = 50
SUN_SPEED = 1  # Pixels per frame


class SunsetSimulation(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.sun_y = SCREEN_HEIGHT - SUN_RADIUS  # Start the sun at the top
        self.sun_color = arcade.color.YELLOW  # Initial sun color
        self.horizon_y = SCREEN_HEIGHT // 2  # The "ground" level

    def on_draw(self):
        self.clear()
        arcade.set_background_color(arcade.color.SKY_BLUE)

        # Draw the ground
        arcade.draw.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, self.horizon_y, 0,
                                          arcade.color.DARK_GREEN)

        # Draw the sun
        arcade.draw_circle_filled(SCREEN_WIDTH // 2, self.sun_y, SUN_RADIUS,
                                  self.sun_color)

    def on_update(self, delta_time):
        """ Movement and game logic """
        # Move the sun down
        self.sun_y -= SUN_SPEED * delta_time * 60  # Adjust speed based on frame rate

        # Change color as it gets close to the horizon (optional, example logic)
        if self.sun_y < self.horizon_y + SUN_RADIUS:
            # Gradually shift towards red/orange
            self.sun_color = arcade.color.ORANGE
        if self.sun_y < self.horizon_y:
            # Stop the sun when it goes below the horizon
            self.sun_y = self.horizon_y
            self.sun_color = arcade.color.DARK_ORANGE
            # Consider adding logic to end the simulation or transition to night


def main():
    """ Main method """
    game = SunsetSimulation(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
