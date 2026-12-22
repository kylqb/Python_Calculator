import tkinter as tk
from math import sqrt 


#declare buttons
button_keys=[
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

operators = ['÷', 'x', '-', '+', '=', '√']
functions = ['AC', '+/-', '%']
rows = len(button_keys)
columns = len(button_keys[0])

#colors
colors = {"espresso" : "#5A2A27",
          "terracotta" : "#8D5B4C",
          "mauve" : "#5C4742",
          "taupe" :"#A5978B",
          "silver" : "#C4BBAF",
          "orange" : "#F7954A"}

#window setup
window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)  #keeps window fixed size
frame = tk.Frame(window)

#buttons and label
label = tk.Label(frame, text= "0", font= ("Arial, 45"),
                 foreground=colors["silver"], background=colors["mauve"], 
                 anchor="e", width= columns)
label.grid(row=0, column=0, columnspan=columns, sticky="we")

for row in range(rows):
    for column in range(columns):
        value = button_keys[row][column]
        button = tk.Button(frame, text=value, font=("Arial", 30),
                           width=columns-1, height=1,
                           command=lambda value=value: button_clicked(value))
        if value in functions:
            button.config(foreground=colors["orange"], background=colors["espresso"])
        elif value in operators:
            button.config(foreground=colors["orange"], background=colors["espresso"])
        else:
            button.config(foreground=colors["silver"], background=colors["terracotta"])
        button.grid(row=row+1, column=column)

frame.pack()
A = "0"
operator = None
B = None


def clear_all():
    global A,B, operator

    A = "0"
    operator = None
    B = None


def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def button_clicked(value):
    global operators, functions,label, A, B, operator

    if  value in operators:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA= float(A)
                numB= float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal (numA+numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal (numA-numB)
                elif operator == "x":
                    label["text"] = remove_zero_decimal (numA*numB)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal (numA/numB)

                clear_all()
                
        elif value in "+-x÷√":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
                operator = value

                if operator == "√":
                    numA = float(A)
                    square = sqrt(numA)
                    label["text"] = remove_zero_decimal(square)


    elif value in functions:
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    else: #digits or .
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"]== "0":
                label["text"]=value #replace 0
            else: 
                label["text"] +=value #appead digit
#center the window on the screen
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2)-(window_width/2))
window_y = int((screen_height/2)-(window_height/2))

#format(W*H + X+Y)
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")


window.mainloop()