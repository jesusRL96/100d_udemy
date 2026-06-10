
from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")


class ScoreBoard(Turtle):
    score: int

    def __init__(self) -> None:
        super().__init__()
        self.l_score = 0
        self.r_score = 0
        self.penup()
        self.color("white")
        self.update_score()
        self.hideturtle()

    def update_score(self) -> None:
        self.clear()
        self.goto(-100, 250)
        self.write(f"{self.l_score}", align=ALIGNMENT, font=FONT)
        self.goto(100, 250)
        self.write(f"{self.r_score}", align=ALIGNMENT, font=FONT)

    def print_text(self, text:str, position:tuple) -> None:
        self.goto(*position)
        self.write(text, align=ALIGNMENT, font=FONT)
