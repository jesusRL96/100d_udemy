from __future__ import annotations
from turtle import Turtle
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from paddle import Paddle

PADDLE_HALF_HEIGHT = 50  # 5 squares * 20px / 2
BALL_RADIUS = 10  # 20px / 2
PADDLE_HALF_WIDTH = 10  # 1 square * 20px / 2
COLLISION_DISTANCE = PADDLE_HALF_WIDTH + BALL_RADIUS  # 20px
Y_TOLERANCE = PADDLE_HALF_HEIGHT + BALL_RADIUS  # 60px


class Ball(Turtle):
    def __init__(self) -> None:
        self.move_speed = 0.005
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.border_y = 280
        self.x_move = 1
        self.y_move = 1

    def move(self):
        if abs(self.ycor()) >= self.border_y:
            self.y_move *= -1
            self.increase_speed()
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def paddle_collision(self, paddle: Paddle):
        if paddle.collision:
            return False

        # Direction from paddle to ball: +1 if paddle is on the left, -1 if on the right
        direction = 1 if paddle.xcor() < 0 else -1
        expected_ball_x = paddle.xcor() + direction * COLLISION_DISTANCE

        is_aligned_x = abs(self.xcor() - expected_ball_x) < 5
        is_aligned_y = abs(self.ycor() - paddle.ycor()) < Y_TOLERANCE

        if is_aligned_x and is_aligned_y:
            self.increase_speed()
            paddle.collision = True
            self.x_move *= -1
            return True
        return False

    def paddle_misses_ball(self):
        if self.xcor() > 380 or self.xcor() < -380:
            self.reset_possition()
            self.x_move *= -1
            return True
        return False

    def reset_possition(self):
        self.goto(0, 0)

    def increase_speed(self):
        if self.move_speed > 0.00009:
            self.move_speed *= 0.9
