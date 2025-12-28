from tkinter import *

window = Tk()
window.title("Mile to Km COnverter")
window.minsize(width=500, height=300)
window.config(padx=200, pady=200)


def button_click():
    miles = float(input.get())
    km = round(miles * 1.60934)
    label_3.config(text=km)

# Entry
input = Entry(width=7)
input.grid(column=1, row=0)



# Label
label_1 = Label(text="Miles")
label_1.grid(column=2, row=0)

label_2 = Label(text="is equal to")
label_2.grid(column=0, row=1)

label_3 = Label(text=0)
label_3.grid(column=1, row=1)

label_4 = Label(text="km")
label_4.grid(column=2, row=1)

# Button
button = Button(text="calculate", command=button_click)
button.grid(column=1,row=2)





window.mainloop()
