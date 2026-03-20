"""
Maxim Frolov
405
le code si dessous fais un dessin utlisant aracde library
"""

import arcade


WINDOW_WIDTH = 1280
SCREEN_HEIGHT = 720
WINDOW_TITLE = "farm"


class GameView(arcade.View):

    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.SKY_BLUE

    def draw_circle(self):
        arcade.draw.draw_circle_filled(195, 600, 60, arcade.color.YELLOW)

    def draw_triangle(self):
        arcade.draw_triangle_filled(400, 350, 800, 350, 600, 500, arcade.color.DARK_BROWN)

    def draw_rectangle(self):
        arcade.draw.draw_lrbt_rectangle_filled(0, 1280,  0, 150,  arcade.color.DARK_GREEN)
        arcade.draw_lrbt_rectangle_filled(450, 750, 150, 350, arcade.color.BRICK_RED)
        arcade.draw_lrbt_rectangle_filled(525, 675, 150, 250, arcade.color.WHITE)
        arcade.draw_lrbt_rectangle_filled(530, 670, 150, 245, arcade.color.BRICK_RED)

        arcade.draw_lrbt_rectangle_filled(875, 1025, 200, 275, arcade.color.DARK_BROWN)

    def draw_ligne(self):
        arcade.draw_line(start_x=530, start_y=245, end_x=670, end_y=150, color=arcade.color.WHITE, line_width=3)
        arcade.draw_line(start_x=670, start_y=245, end_x=530, end_y=150, color=arcade.color.WHITE, line_width=3)

        arcade.draw_line(start_x=900, start_y=200, end_x=900, end_y=150, color=arcade.color.WHITE, line_width=5)
        arcade.draw_line(start_x=1000, start_y=200, end_x=1000, end_y=150, color=arcade.color.WHITE, line_width=5)

        arcade.draw_line(start_x=195, start_y=525, end_x=195, end_y=460, color=arcade.color.YELLOW, line_width=5)
        arcade.draw_line(start_x=35, start_y=600, end_x=110, end_y=600, color=arcade.color.YELLOW, line_width=5)
        arcade.draw_line(start_x=270, start_y=600, end_x=350, end_y=600, color=arcade.color.YELLOW, line_width=5)
        arcade.draw_line(start_x=195, start_y=675, end_x=195, end_y=800, color=arcade.color.YELLOW, line_width=5)

    def draw_ellipse(self):
        arcade.draw_ellipse_filled(200, 200, 140, 90, arcade.color.WHITE)

        arcade.draw_ellipse_filled(160, 220, 60, 40, arcade.color.WHITE)
        arcade.draw_ellipse_filled(240, 220, 60, 40, arcade.color.WHITE)
        arcade.draw_ellipse_filled(175, 185, 50, 30, arcade.color.WHITE)
        arcade.draw_ellipse_filled(225, 185, 50, 30, arcade.color.WHITE)

        arcade.draw_ellipse_filled(260, 215, 55, 45, arcade.color.GRAY)

    def draw_arc(self):
        arcade.draw_arc_filled(160, 150, 15, 30, arcade.color.BLACK, 0, 180)
        arcade.draw_arc_filled(180, 150, 15, 30, arcade.color.BLACK, 0, 180)
        arcade.draw_arc_filled(220, 150, 15, 30, arcade.color.BLACK, 0, 180)
        arcade.draw_arc_filled(240, 150, 15, 30, arcade.color.BLACK, 0, 180)

    def draw_polygone(self):
        arcade.draw_polygon_filled(

            [(500, 300), (520, 320), (540, 300), (540, 270), (520, 250), (500, 270)], arcade.color.LIGHT_BLUE)
        arcade.draw_polygon_filled(
            [(660, 300), (680, 320), (700, 300), (700, 270), (680, 250), (660, 270)], arcade.color.LIGHT_BLUE)

    def reset(self):
        pass

    def on_draw(self):
        self.clear()
        self.draw_circle()
        self.draw_rectangle()
        self.draw_triangle()
        self.draw_ligne()
        self.draw_ellipse()
        self.draw_arc()
        self.draw_polygone()

        arcade.draw_text(text="Max Farms", x=890, y=225, color=arcade.color.WHITE, font_size=20,)

        arcade.draw_point(270, 220, arcade.color.BLACK, 8)


def main():
    window = arcade.Window(WINDOW_WIDTH, SCREEN_HEIGHT, WINDOW_TITLE)
    game = GameView()
    window.show_view(game)
    arcade.run()


if __name__ == "__main__":
    main()
