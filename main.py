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
color_espresso = "#5A2A27"
color_terracotta = "#8D5B4C"
color_mauve = "#5C4742"
color_taupe = "#A5978B"
color_silver = "#C4BBAF"
color_orange = "#F7954A"

#window setup
window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)  #keeps window fixed size
frame = tk.Frame(window)

#buttons and label
label = tk.Label(frame, text= "0", font= ("Arial, 45"),
                 foreground=color_silver, background=color_mauve, 
                 anchor="e")
label.grid(row=0, column=0, columnspan=columns, sticky="we")

for row in range(rows):
    for column in range(columns):
        value = button_keys[row][column]
        button = tk.Button(frame, text=value, font=("Arial", 30),
                           width=columns-1, height=1,
                           command=lambda value=value: button_clicked(value))
        if value in functions:
            button.config(foreground=color_orange, background=color_espresso)
        elif value in operators:
            button.config(foreground=color_orange, background=color_espresso)
        else:
            button.config(foreground=color_silver, background=color_terracotta)
        button.grid(row=row+1, column=column)

frame.pack()


def button_clicked(value):
    pass


window.mainloop()