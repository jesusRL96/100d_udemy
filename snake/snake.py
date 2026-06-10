from turtle import Turtle


class Snake:
    def __init__(
        self,
        segments_number: int,
    ) -> None:
        self.segments: list[Turtle] = []
        turtle_possition = [0, 0]
        for _ in range(segments_number):
            self.segments.append(self._add_segment(tuple(turtle_possition)))
            turtle_possition[0] -= 20
        self.head: Turtle = self.segments[0]

    def move_forward(self):
        for i in range(len(self.segments) - 1, 0, -1):
            xn, yn = self.segments[i - 1].pos()
            self.segments[i].setpos(xn, yn)
        self.head.forward(10)

    def turn_head(self, heading_angle: int):
        self.head.setheading(self.head.heading() + heading_angle)
        self.move_forward()

    def _add_segment(self, turtle_possition: tuple) -> Turtle:
        t = Turtle(shape="square")
        t.penup()
        t.color("white")
        t.setpos(turtle_possition[0], turtle_possition[1])
        return t

    def grow(self):
        self.segments.append(self._add_segment(self.segments[-1].pos()))
