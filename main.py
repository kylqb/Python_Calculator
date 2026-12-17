import tkinter as tk


#declare buttons
button_keys=[
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

operators = ['÷', 'x', '-', '+', '=']
functions = ['AC', '+/-', '%']
rows = len(button_keys)
columns = len(button_keys[0])

#colors
color_darkgreen = "#3C4D3E"
color_green = "#527553"
color_beige = "#EECAC1"
color_offwhite = "#FFF3E7"

#window setup
window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)  #keeps window fixed size
frame = tk.Frame(window)

#buttons and label
label = tk.Label(frame, text= "0", font= ("Arial, 45"),
                 background=color_green, foreground=color_offwhite)
label.grid(row=0, column=0, columnspan=columns)

for row in range(rows):
    for column in range(columns):
        value = button_keys[row][column]
        button = tk.Button(frame, text=value, font=("Arial", 30),
                           width=columns-1, height=1,
                           command=lambda value=value: button_clicked(value))
        button.grid(row=row+1, column=column)

frame.pack()


def button_clicked(value):
    pass



window.mainloop()