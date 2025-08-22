from tkinter import *

window = Tk()
window.title("Mile-Kilometers-Converter")
window.minsize(width=300, height=100)
window.config(padx=30, pady=30)

miles_input = Entry(width=10)
miles_input.grid(column=1, row=0)

miles_label = Label(text="Miles", font=("Arial", 22))
miles_label.grid(column=2, row=0)

is_equal_label = Label(text="is equal to", font=("Arial", 20))
is_equal_label.grid(column=0, row=1)

result_label = Label(text=0, font=("Arial", 20))
result_label.grid(column=1, row=1)

kilometer_label = Label(text="Km", font=("Arial", 20))
kilometer_label.grid(column=2, row=1)


def miles_to_km():
    new_mile = float(miles_input.get())
    km = new_mile * 1.6
    round_num = round(km, 2)
    result_label["text"] = round_num


button = Button(text="Calculate", command=miles_to_km)
button.grid(column=1, row=2)


window.mainloop()