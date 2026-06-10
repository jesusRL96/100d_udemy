from turtle import Screen, Turtle, color, shapesize

from pong import Paddle, Ball, ScoreBoard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)


screen.listen()
r_paddle = Paddle(350, 0, screen, "Up", "Down")
l_paddle = Paddle(-350, 0, screen, "w", "s")
ball = Ball()

screen.update()
time.sleep(3)
game_over = False
MAXIMUM_POINTS = 5
scoreboard = ScoreBoard()
while not game_over:
    time.sleep(ball.move_speed)
    ball.move()
    # collision with paddle
    r_paddle.collision = (
        False if ball.paddle_collision(l_paddle) else r_paddle.collision
    )
    l_paddle.collision = (
        False if ball.paddle_collision(r_paddle) else l_paddle.collision
    )
    if ball.paddle_misses_ball():
        if ball.x_move < 0:
            scoreboard.l_score += 1
        else:
            scoreboard.r_score += 1
        scoreboard.update_score()
        screen.update()
        time.sleep(2)
    if scoreboard.l_score == MAXIMUM_POINTS or scoreboard.r_score == MAXIMUM_POINTS:
        game_over = True
        print(f"player {'left' if scoreboard.l_score == MAXIMUM_POINTS else 'right'} won")
    screen.update()

screen.exitonclick()
