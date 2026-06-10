from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, x: int, y: int, screen, key_up: str, key_down: str) -> None:
        super().__init__()
        self.score = 0
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.color("white")
        self.penup()
        self.goto(x, y)
        self.screen = screen
        self.screen.onkey(self.go_up, key_up)
        self.screen.onkey(self.go_down, key_down)
        self.collision = False

    def go_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def go_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)
