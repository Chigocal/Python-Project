from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self, difficulty="normal"):
        super().__init__()
        self.difficulty = difficulty
        self.shape("circle")
        self.penup()
        self.set_food_color()
        self.shapesize(stretch_len=0.7, stretch_wid=0.7)
        self.speed("fastest")
        self.refresh()
    
    def set_food_color(self):
        """Set food color based on difficulty"""
        if self.difficulty == "easy":
            self.color("red")
        elif self.difficulty == "hard":
            self.color("#FF1493")  # Deep pink
        else:  # normal
            self.color("#FF4500")  # Orange red
    
    def refresh(self):
        """Place food at random location within game area"""
        random_x = random.randint(-370, 370)
        random_y = random.randint(-370, 370)
        self.goto(random_x, random_y)