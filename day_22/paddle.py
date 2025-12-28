from turtle import Turtle
MOVE_DISTANCE = 20

class Paddle(Turtle):

    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.color("white")
        self.penup()
        self.goto(position)
        self.speed("fastest")

    def go_up(self):
            y = self.ycor() + MOVE_DISTANCE
            self.goto(self.xcor(),y)

    def go_down(self):
            y = self.ycor() - MOVE_DISTANCE
            self.goto(self.xcor(),y)
