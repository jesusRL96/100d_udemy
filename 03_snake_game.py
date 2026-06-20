import time
from turtle import Screen, Turtle, textinput

from snake.food import Food
from snake.scoreboard import ScoreBoard
from snake.snake import Snake


def draw_screen_border():
    # Get dimensions (subtracting a small amount ensures the border is visible)
    w = 300
    h = 300

    # Create a turtle to draw the border
    border_pen = Turtle()
    border_pen.color("white")
    border_pen.hideturtle()
    border_pen.speed(0)
    border_pen.penup()

    # Move to the bottom-left corner and draw the box
    border_pen.goto(-w, -h)
    border_pen.pendown()
    border_pen.pensize(1)
    for _ in range(2):
        border_pen.forward(w * 2)
        border_pen.left(90)
        border_pen.forward(h * 2)
        border_pen.left(90)


def setup_game():
    global screen
    screen.bgcolor("black")
    screen.setup(width=600, height=600)
    screen.tracer(0)
    draw_screen_border()


def start_new_game() -> ScoreBoard:
    global snake
    snake.reset()

    global scoreboard
    scoreboard.reset()

    global screen
    screen.listen()
    screen.onkey(lambda: snake.turn_head(90), "Left")
    screen.onkey(lambda: snake.turn_head(-90), "Right")

    global food_list
    for f in food_list:
        f.hideturtle()
        f.clear()
        del f

    food = Food()
    food_list.append(food)
    game_over = False
    INITIAL_SPEED = 30
    LIMIT_SPEED = 50
    SPEED_INCREMENT = 1
    speed = INITIAL_SPEED

    while not game_over:
        if speed <= LIMIT_SPEED:
            speed = INITIAL_SPEED + (scoreboard.score * SPEED_INCREMENT)
        snake.move_forward()
        time.sleep(1 / speed)
        screen.update()
        # detect collision with food
        if snake.head.distance(food) < 16:
            food.refresh()
            scoreboard.score += 1
            scoreboard.update_score()
            snake.grow()
        # detect collision with wall
        if not (-280 <= snake.head.xcor() <= 280) or not (
            -280 <= snake.head.ycor() <= 280
        ):
            game_over = True

        # detect collision with itself
        if any([snake.head.distance(x) < 2 for x in snake.segments if x != snake.head]):
            game_over = True
    return scoreboard


screen = Screen()
snake = Snake(segments_number=3)
scoreboard = ScoreBoard()
food_list: list[Food] = []


def main():
    setup_game()
    new_game = True
    global screen
    while new_game:
        scoreboard = start_new_game()
        scoreboard.set_new_high_score()
        scoreboard.print_text("GAME OVER", (0, 0))
        scoreboard.print_text("Start New Game?", (0, -30))
        new_game = textinput("new game", "Y: yes").lower() == "y"
    screen.exitonclick()


if __name__ == "__main__":
    main()
