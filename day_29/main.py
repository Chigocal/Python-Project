from tkinter import *
from tkinter import messagebox
from random import choice, randint,shuffle
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = []

    password_letters = [choice(letters) for char in range(randint(8, 10))]
    password_symbols = [choice(symbols) for char in range(randint(2, 4))]
    password_numbers= [choice(numbers) for char in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    username = username_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": username,
            "password": password,
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showwarning(title="Opps", message="Please don't leave any field empty!")
    else:
        try:
            with open("./day_29/data.json", mode="r") as data_file:
                # Reading old data
                data = json.load (data_file)
                # Updating old data with new data
                data.update(new_data)

            with open("./day_29/data.json",mode="w") as data_file:
                # Saving updated data
                json.dump(data, data_file, indent=4)

        except FileNotFoundError:
            with open("./day_29/data.json", mode="w") as data_file:
                json.dump(new_data, data_file, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)

# ---------------------------- FIND PASSWORD ------------------------------- #

def find_password():
    website = website_entry.get()

    try:
        with open("./day_29/data.json", mode="r") as data_file:
            data = json.load(data_file)
            data_email = data[website]["email"]
            data_password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {data_email} \nPassword: {data_password}")
    except KeyError:
        messagebox.showerror(message=f"No Data File Found from {website}")
    except FileNotFoundError:
        messagebox.showerror(message="No Data File Found")

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)


canvas = Canvas(width=200, height=200)
logo_img = PhotoImage(file ="./day_29/logo.png")
canvas.create_image(100, 100, image =logo_img)
canvas.grid(row=0, column=1)

# Entry
website_entry = Entry(width=33)
website_entry.grid(row=1, column=1)
website_entry.focus()

username_entry = Entry(width=51)
username_entry.grid(row=2, column=1, columnspan=2)
username_entry.insert(0, "caleb@gmail.com")

password_entry = Entry(width=33)
password_entry.grid(row=3, column=1)

# Label
website_label = Label(text="Website:")
website_label.grid(row=1,column=0)

username_label = Label(text="Email/Username:")
username_label.grid(row=2,column=0)

password_label = Label(text="Password:")
password_label.grid(row=3,column=0)

# Button
password_btn = Button(text="Generate Password", highlightthickness=0, command=generate_password)
password_btn.grid(row=3, column=2)

add_btn = Button(text="Add", width=44, highlightthickness=0, command=save)
add_btn.grid(row=4, column=1, columnspan=2)

search_btn = Button(text="Search", highlightthickness=0, width=14, command=find_password)
search_btn.grid(row=1, column=2)


window.mainloop()