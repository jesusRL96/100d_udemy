import os
from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")
DATA_PATH = "./snake/data.txt"

class ScoreBoard(Turtle):
    score: int

    def __init__(self) -> None:
        super().__init__()
        self.goto(0, 250)
        self.color("white")
        self.hideturtle()
        self.score = 0
        self.high_score = 0
        if os.path.isfile(DATA_PATH):
            with open(DATA_PATH) as f:
                high_score = f.read()
                if high_score.isnumeric():
                    self.high_score = int(high_score)
        self.update_score()

    def update_score(self) -> None:
        self.clear()
        self.write(f"Score: {self.score}   High score: {self.high_score}", align=ALIGNMENT, font=FONT)

    def print_text(self, text:str, position:tuple) -> None:
        self.goto(*position)
        self.write(text, align=ALIGNMENT, font=FONT)

    def reset(self) -> None:
        self.clear()
        self.goto(0, 250)
        if self.score > self.high_score:
            self.high_score = self.score
        self.score = 0
        self.update_score()

    def set_new_high_score(self):
        high_score = self.high_score if self.high_score > self.score else self.score
        with open(DATA_PATH, mode="w") as f:
            f.write(str(high_score))
