from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a colour: ")
colours = ["red", "orange", "yellow", "green", "blue", "purple"]
y_position = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0,6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colours[turtle_index])
    new_turtle.penup()
    new_turtle.teleport(x=-230, y=y_position[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
   
   for turtle in all_turtles:
      if turtle.xcor() > 230:
          is_race_on = False
          winning_colour = turtle.pencolor()
          if winning_colour == user_bet:
              print(f"You've won! The {winning_colour} turtle is the winner!")
          else:
              print(f"You've lost! The {winning_colour} turtle is the winner!")
              


      rand_distance = random.randint(0,10)
      turtle.forward(rand_distance)

# def move_forward():
#     tim.forward(10)

# def move_backward():
#     tim.backward(10)

# def move_clockwise():
#     tim.left(10)

# def move_anti_clockwise():
#     tim.right(10)

# def clear_screen():
#     tim.reset()

# screen.listen()
# screen.onkey(key="W", fun=move_forward)
# screen.onkey(key="S", fun=move_backward)
# screen.onkey(key="A", fun=move_clockwise)
# screen.onkey(key="D", fun=move_anti_clockwise)
# screen.onkey(key="C", fun=clear_screen)


screen.exitonclick()