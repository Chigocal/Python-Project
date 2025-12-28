from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"

window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, background=BACKGROUND_COLOR)

canvas = Canvas(width=800, height=526, background=BACKGROUND_COLOR, highlightthickness=0)
card_front = PhotoImage(file="./day_31/1. flash-card-project-start/images/card_front.png")
card_back = PhotoImage(file="./day_31/1. flash-card-project-start/images/card_back.png")
canvas_image = canvas.create_image(400, 263, image=card_front)
language = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
word = canvas.create_text(400, 263, text="Word", font=("Ariel", 50, "bold"))
canvas.grid(row=0, column=0, columnspan=2)


flip_timer = None
current_card = {}
known_cards = []

def flip_card():
    if not current_card:
        return
    canvas.itemconfig(canvas_image, image=card_back)
    canvas.itemconfig(language, text="English", fill="white")
    canvas.itemconfig(word, text=current_card["English"], fill="white")

def next_card():
    global current_card, flip_timer
    if flip_timer is not None:  
         window.after_cancel(flip_timer)
         
    current_card = random.choice(data)
    canvas.itemconfig(language, text="French", fill="black")
    canvas.itemconfig(word, text=current_card["French"], fill="black")
    canvas.itemconfig(canvas_image, image=card_front)
    flip_timer = window.after(3000, func=flip_card) 

def is_known():
    global data
    try:
        data.remove(current_card)
        new_data = pandas.DataFrame(data)
        new_data.to_csv("./day_31/1. flash-card-project-start/data/french_words.csv")
        known_cards.append(current_card)
    except ValueError:
        pass
    learned_words = pandas.DataFrame(known_cards)
    learned_words.to_csv("./day_31/1. flash-card-project-start/data/known_words.csv")
    next_card()

def is_unknown():
    next_card()
#  Button
cross_image = PhotoImage(file="./day_31/1. flash-card-project-start/images/wrong.png")
unknown_button = Button(image=cross_image, highlightthickness=0, command=is_unknown)
unknown_button.grid(row=1, column=0)

check_image = PhotoImage(file="./day_31/1. flash-card-project-start/images/right.png")
known_button = Button(image=check_image, highlightthickness=0, command=is_known)
known_button.grid(row=1, column=1)


data = pandas.read_csv("./day_31/1. flash-card-project-start/data/french_words.csv").to_dict(orient="records")

next_card()


window.mainloop()