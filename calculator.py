import tkinter as tk
import math
# -------------------------------
# Main Window
# -------------------------------
root = tk.Tk()
root.title("Calculator")
root.geometry("300x450")
root.configure(bg="#f3f3f3")
root.resizable(True, False)

# -------------------------------
# Variables
# -------------------------------
expression = ""
current_input = tk.StringVar()
current_input.set("0")

# -------------------------------
# Functions
# -------------------------------
def update_display(value):
    current_input.set(value)

def button_click(value):
    global expression

    if current_input.get() == "0" and value not in [".", "+", "-", "*", "/"]:
        expression = value
    else:
        expression += value

    update_display(expression)

def clear_all():
    global expression
    expression = ""
    update_display("0")

def clear_entry():
    global expression
    expression = ""
    update_display("0")

def backspace():
    global expression
    expression = expression[:-1]
    if expression == "":
        update_display("0")
    else:
        update_display(expression)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        update_display(result)
        expression = result
    except:
        update_display("Error")
        expression = ""

def percent():
    global expression
    try:
        result = str(eval(expression) / 100)
        update_display(result)
        expression = result
    except:
        update_display("Error")
        expression = ""

def reciprocal():
    global expression
    try:
        result = str(1 / float(eval(expression)))
        update_display(result)
        expression = result
    except:
        update_display("Error")
        expression = ""

def square():
    global expression
    try:
        result = str(float(eval(expression)) ** 2)
        update_display(result)
        expression = result
    except:
        update_display("Error")
        expression = ""

def square_root():
    global expression
    try:
        result = str(math.sqrt(float(eval(expression))))
        update_display(result)
        expression = result
    except:
        update_display("Error")
        expression = ""

def plus_minus():
    global expression
    try:
        result = str(-1 * float(eval(expression)))
        update_display(result)
        expression = result
    except:
        update_display("Error")
        expression = ""

# -------------------------------
# Top Header
# -------------------------------
header = tk.Frame(root, bg="#f3f3f3", height=20)
header.pack(fill="x", padx=10, pady=(10, 5))

# -------------------------------
# Display Area
# -------------------------------
display_frame = tk.Frame(root, bg="#f3f3f3")
display_frame.pack(fill="x", padx=10, pady=10)

display = tk.Label(
    display_frame,
    textvariable=current_input,
    anchor="e",
    bg="#f3f3f3",
    fg="black",
    font=("Arial",15),
    padx=10,
    pady=15
)
display.pack(fill="both")


# -------------------------------
# Button Style
# -------------------------------
btn_font = ("Arial", 18)

def create_button(parent, text, row, col, command=None, bg="#e9e9e9", fg="black", colspan=1):
    btn = tk.Button(
        parent,
        text=text,
        font=btn_font,
        bg=bg,
        fg=fg,
        bd=1,
        relief="solid",
        activebackground="white",
        command=command,
        width=5,
        height=2
    )
    btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)
    return btn

# -------------------------------
# Buttons Frame
# -------------------------------
buttons_frame = tk.Frame(root, bg="#f3f3f3")
buttons_frame.pack(expand=True, fill="both", padx=10, pady=(0, 10))

for i in range(6):
    buttons_frame.rowconfigure(i, weight=1)

for j in range(4):
    buttons_frame.columnconfigure(j, weight=1)

# Row 0
create_button(buttons_frame, "%", 0, 0, percent,bg="white")
create_button(buttons_frame, "CE", 0, 1, clear_entry,bg="white")
create_button(buttons_frame, "C", 0, 2, clear_all,bg="white")
create_button(buttons_frame, "⌫", 0, 3, backspace,bg="white")

# Row 1
create_button(buttons_frame, "1/x", 1, 0, reciprocal,bg="white")
create_button(buttons_frame, "x²", 1, 1, square,bg="white")
create_button(buttons_frame, "√x", 1, 2, square_root,bg="white")
create_button(buttons_frame, "÷", 1, 3, lambda: button_click("/"),bg="white")

# Row 2
create_button(buttons_frame, "7", 2, 0, lambda: button_click("7"), bg="white")
create_button(buttons_frame, "8", 2, 1, lambda: button_click("8"), bg="white")
create_button(buttons_frame, "9", 2, 2, lambda: button_click("9"), bg="white")
create_button(buttons_frame, "×", 2, 3, lambda: button_click("*"), bg="white")

# Row 3
create_button(buttons_frame, "4", 3, 0, lambda: button_click("4"), bg="white")
create_button(buttons_frame, "5", 3, 1, lambda: button_click("5"), bg="white")
create_button(buttons_frame, "6", 3, 2, lambda: button_click("6"), bg="white")
create_button(buttons_frame, "−", 3, 3, lambda: button_click("-"), bg="white")

# Row 4
create_button(buttons_frame, "1", 4, 0, lambda: button_click("1"), bg="white")
create_button(buttons_frame, "2", 4, 1, lambda: button_click("2"), bg="white")
create_button(buttons_frame, "3", 4, 2, lambda: button_click("3"), bg="white")
create_button(buttons_frame, "+", 4, 3, lambda: button_click("+"), bg="white")

# Row 5
create_button(buttons_frame, "+/-", 5, 0, plus_minus, bg="white")
create_button(buttons_frame, "0", 5, 1, lambda: button_click("0"), bg="white")
create_button(buttons_frame, ".", 5, 2, lambda: button_click("."), bg="white")
create_button(buttons_frame, "=", 5, 3, calculate, bg="#0078D7", fg="white")

root.mainloop()
