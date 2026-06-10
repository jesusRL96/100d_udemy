import turtle as t
from turtle import Screen


t1 = t.Turtle()
screen = Screen()
screen.screensize(100, 100)
screen.listen()


def clear_screen():
    t1.clear()
    t1.penup()
    t1.home()
    t1.pendown()



if __name__ == "__main__":
    screen.onkey(lambda: t1.forward(10), "space")
    screen.onkey(lambda: t1.forward(10), "w")
    screen.onkey(lambda: t1.backward(10), "s")
    screen.onkey(lambda: t1.setheading(t1.heading() - 10), "a")
    screen.onkey(lambda: t1.setheading(t1.heading() + 10), "d")
    screen.onkey(clear_screen, "c")
    screen.exitonclick()
