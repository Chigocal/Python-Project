import pandas
import turtle

screen = turtle.Screen()
screen.title("U.S States Game")

image = "./day_25/blank_states_img.gif"
screen.addshape(image)
map = turtle.Turtle(image)
tim = turtle.Turtle()
tim.hideturtle()
tim.penup()
tim.speed("fastest")

score = 0
answer_list = []

def answer():
     return screen.textinput(title=f"{score}/50 states correct", prompt="what's another state's name?").title()

guess_is_on = True
while guess_is_on:

    if score != 50:

        answer_state = answer()
        if answer_state is None or answer_state == "Exit":
            missing_states = [state for state in states if state not in answer_list]
            new_data = pandas.DataFrame(missing_states)
            new_data.to_csv("./day_25/states_to_learn.csv")
            guess_is_on = False
            
        data = pandas.read_csv("./day_25/50_states.csv")
        states = data["state"]
        x = data["x"]
        y = data["y"]
        if answer_state in states.to_list():

            if answer_state not in answer_list:
                answer_list.append(answer_state)
                score += 1
                x_pos = data[data["state"] == answer_state]["x"].to_list()
                y_pos = data[data["state"] == answer_state]["y"].to_list()
                tim.goto(x_pos[0], y_pos[0])
                tim.write(arg=answer_state)
    else:
        guess_is_on = False





