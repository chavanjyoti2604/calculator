import tkinter as tk


def switch_to_arithmetic():
    clear_frame()
    create_arithmetic_interface()


def switch_to_area():
    clear_frame()
    create_area_interface()


def clear_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()


# Function to create Arithmetic interface
def create_arithmetic_interface():
    def button_click(value):
        current = entry_arith.get()
        entry_arith.delete(0, tk.END)
        entry_arith.insert(0, current + value)

    def backspace():
        current = entry_arith.get()
        entry_arith.delete(len(current) - 1, tk.END)

    def clear():
        entry_arith.delete(0, tk.END)

    def calculate_expression():
        try:
            expression = entry_arith.get()
            result = eval(expression)
            entry_arith.delete(0, tk.END)
            entry_arith.insert(0, str(result))
        except Exception:
            entry_arith.delete(0, tk.END)
            entry_arith.insert(0, "Error")

    # Entry field for arithmetic input
    entry_arith = tk.Entry(main_frame, width=20, font=("Arial", 18))
    entry_arith.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

    # Buttons for numbers and operators
    button_texts = [
        ("1", 1, 0), ("2", 1, 1), ("3", 1, 2),
        ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
        ("7", 3, 0), ("8", 3, 1), ("9", 3, 2),
        ("0", 4, 1), ("+", 1, 3), ("-", 2, 3),
        ("*", 3, 3), ("/", 4, 3), ("=", 4, 2),
    ]

    for text, row, col in button_texts:
        button = tk.Button(main_frame, text=text, font=("Arial", 14), width=5, height=2,
                           command=lambda t=text: button_click(t) if t != "=" else calculate_expression())
        button.grid(row=row, column=col, padx=5, pady=5)

    # Backspace and Clear buttons
    clear_button = tk.Button(main_frame, text="Clear", font=("Arial", 14), width=10, command=clear)
    clear_button.grid(row=5, column=0, columnspan=2, pady=5)

    backspace_button = tk.Button(main_frame, text="Backspace", font=("Arial", 14), width=10, command=backspace)
    backspace_button.grid(row=5, column=2, columnspan=2, pady=5)


# Function to create Area Calculation interface
def create_area_interface():
    def button_click(value):
        current_widget = root.focus_get()
        if isinstance(current_widget, tk.Entry):
            current = current_widget.get()
            current_widget.delete(0, tk.END)
            current_widget.insert(0, current + value)

    def backspace():
        current_widget = root.focus_get()
        if isinstance(current_widget, tk.Entry):
            current = current_widget.get()
            current_widget.delete(len(current) - 1, tk.END)

    def clear():
        entry_value.delete(0, tk.END)
        entry_value2.delete(0, tk.END)
        result_label.config(text="Area: -")

    def calculate_area():
        shape = shape_var.get()
        try:
            if shape == "Square":
                side = float(entry_value.get())
                result = side ** 2
            elif shape == "Rectangle":
                length = float(entry_value.get())
                width = float(entry_value2.get())
                result = length * width
            elif shape == "Circle":
                radius = float(entry_value.get())
                result = 3.14159 * radius ** 2
            else:
                result = "Invalid Shape"
            result_label.config(text=f"Area: {result:.2f} square units")
        except ValueError:
            result_label.config(text="Error: Invalid input!")

    def update_entries(*args):
        shape = shape_var.get()
        if shape == "Square":
            label_value1.config(text="Enter side:")
            label_value2.grid_forget()
            entry_value2.grid_forget()
        elif shape == "Rectangle":
            label_value1.config(text="Enter length:")
            label_value2.config(text="Enter width:")
            label_value2.grid(row=2, column=0, padx=5, pady=5)
            entry_value2.grid(row=2, column=1, padx=5, pady=5)
        elif shape == "Circle":
            label_value1.config(text="Enter radius:")
            label_value2.grid_forget()
            entry_value2.grid_forget()

    # Shape selection buttons
    shape_var = tk.StringVar(value="Square")
    shape_var.trace("w", update_entries)

    square_button = tk.Button(main_frame, text="Square", font=("Arial", 14),
                              command=lambda: shape_var.set("Square"))
    square_button.grid(row=0, column=0, padx=5, pady=5)

    rectangle_button = tk.Button(main_frame, text="Rectangle", font=("Arial", 14),
                                 command=lambda: shape_var.set("Rectangle"))
    rectangle_button.grid(row=0, column=1, padx=5, pady=5)

    circle_button = tk.Button(main_frame, text="Circle", font=("Arial", 14),
                              command=lambda: shape_var.set("Circle"))
    circle_button.grid(row=0, column=2, padx=5, pady=5)

    # Entry fields and labels
    label_value1 = tk.Label(main_frame, text="Enter side:", font=("Arial", 14))
    label_value1.grid(row=1, column=0, padx=5, pady=5)
    entry_value = tk.Entry(main_frame, width=10, font=("Arial", 14))
    entry_value.grid(row=1, column=1, padx=5, pady=5)

    label_value2 = tk.Label(main_frame, text="Enter width:", font=("Arial", 14))
    entry_value2 = tk.Entry(main_frame, width=10, font=("Arial", 14))

    # Calculate button and result display
    calculate_button = tk.Button(main_frame, text="Calculate Area", font=("Arial", 14), command=calculate_area)
    calculate_button.grid(row=3, column=0, columnspan=2, pady=10)

    result_label = tk.Label(main_frame, text="Area: -", font=("Arial", 14))
    result_label.grid(row=4, column=0, columnspan=2, pady=5)

    # Numeric Buttons
    button_texts = [
        ("1", 5, 0), ("2", 5, 1), ("3", 5, 2),
        ("4", 6, 0), ("5", 6, 1), ("6", 6, 2),
        ("7", 7, 0), ("8", 7, 1), ("9", 7, 2),
        ("0", 8, 1)
    ]

    for text, row, col in button_texts:
        button = tk.Button(main_frame, text=text, font=("Arial", 14), width=5, height=2,
                           command=lambda t=text: button_click(t))
        button.grid(row=row, column=col, padx=5, pady=5)

    # Clear and Backspace buttons
    clear_button = tk.Button(main_frame, text="Clear", font=("Arial", 14), width=10, command=clear)
    clear_button.grid(row=9, column=0, columnspan=1, pady=10)

    backspace_button = tk.Button(main_frame, text="Backspace", font=("Arial", 14), width=10, command=backspace)
    backspace_button.grid(row=9, column=1, columnspan=2, pady=10)


# Main window
root = tk.Tk()
root.title("Calculator with Modes")
root.geometry("500x500")

# Top-level buttons to switch modes
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

arithmetic_button = tk.Button(top_frame, text="Arithmetic Operators", font=("Arial", 14),
                              command=switch_to_arithmetic)
arithmetic_button.pack(side="left", padx=10)

area_button = tk.Button(top_frame, text="Area Calculator", font=("Arial", 14),
                        command=switch_to_area)
area_button.pack(side="left", padx=10)

# Main frame for dynamic interfaces
main_frame = tk.Frame(root)
main_frame.pack(expand=True, fill="both")

# Start with Arithmetic interface
switch_to_arithmetic()

# Run the application
root.mainloop()
