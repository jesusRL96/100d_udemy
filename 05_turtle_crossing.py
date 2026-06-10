import time
from turtle import Screen
from turtle_crossing import Player
from turtle_crossing import CarManager
from turtle_crossing import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.update()
screen.listen()
screen.onkey(player.go_up, "Up")

game_over = False
while not game_over:
    time.sleep(0.1)
    car_manager.create_new_car()
    car_manager.move_cars()
    # collision
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_over = True
    # detect finish line
    if player.is_at_finish_line():
        player.goto_home()
        car_manager.level_up()
        scoreboard.increase_level()
    screen.update()

scoreboard.game_over()
screen.exitonclick()

