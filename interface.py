
import tkinter as tk
from tkinter import messagebox
from parser import CalculatorParser
import string
from plotter import FunctionPlotter

class CalculatorUI:

    def __init__(self, window):

        self.window = window

        self.window.title("Scientific Calculator")
        self.window.geometry("500x650")
        self.window.configure(bg="#0B132B")
        self.window.minsize(400, 550)


        self.parser = CalculatorParser()
        self.plotter = FunctionPlotter(self.parser)
        self.angle_mode = "DEG"
        self.create_interface()


    def create_button(self, text):

        button_colors = {
            "#3C3D37": ["C", "DEL", "(", ")", "^", "x²", "x³", "1/x",
                        "+", "-", "*", "/", "="],

            "#697565": ["sqrt", "sin", "cos", "tan", "log", "ln",
                        "pi", "e", "!", "%", "DEG", "RAD"]
        }

        bg_color = "#1E201E"

        for color, buttons in button_colors.items():
            if text in buttons:
                bg_color = color
                break

        return tk.Button(
            self.window,
            text=text,
            font=("Arial", 14, "bold"),
            bg=bg_color,
            fg="white",
            cursor="hand2"
        )

    def validate_number(self, value):

        if len(value) > 200:
            return False

        allowed = string.digits + "+-*/%.()! ^²³"

        if any(char not in allowed for char in value):
            return False

        if value.startswith(("!", "%")):
            return False

        if not self.valid_functions(value):
            return False

        if not self.valid_decimals(value):
            return False

        if not self.valid_operators(value):
            return False

        if not self.valid_brackets(value):
            return False

        return True

    def valid_functions(self, value):

        for function in ["sin", "cos", "tan", "sqrt", "log", "ln"]:

            start = 0

            while True:
                index = value.find(function, start)

                if index == -1:
                    break

                if index > 0 and value[index - 1].isdigit():
                    return False

                start = index + len(function)

        return True


    def valid_decimals(self, value):

        number = ""

        for char in value:

            if char.isdigit() or char == ".":
                number += char

            else:
                if number.count(".") > 1:
                    return False

                number = ""

        return number.count(".") <= 1

    def valid_operators(self, value):

        operators = "+-*/%"

        for i in range(len(value) - 1):

            current = value[i]
            next_char = value[i + 1]

            if current not in operators or next_char not in operators:
                continue

            if current == "*" and next_char == "*":
                if  value[i + 2] == "*":
                    return False
                continue

            if current == "-" and next_char == "-":
                if  value[i + 2] == "-":
                    return False
                continue

            if next_char == "-":
                continue

            return False

        return True

    def valid_brackets(self, value):

        count = 0

        for i, char in enumerate(value):

            if char == "(":
                count += 1

                if i > 0 and value[i - 1].isdigit():
                    return False

            elif char == ")":
                count -= 1

                if count < 0:
                    return False

                if i < len(value) - 1 and value[i + 1].isdigit():
                    return False

        return True

    def add_to_entry(self, value):

        self.entry.configure(validate="none")

        if value in ["sqrt", "sin", "cos", "tan", "log", "ln"]:
            self.entry.insert(tk.END, value + "(")

        elif value == "^":
            self.entry.insert(tk.END, "**")

        elif value == "x²":
            self.entry.insert(tk.END, "²")

        elif value == "1/x":
            self.entry.insert(tk.END, "reciprocal(")

        elif value == "x³":
            self.entry.insert(tk.END, "cube(")

        else:
            self.entry.insert(tk.END, value)

        self.entry.configure(validate="key")

    def calculate_result(self):

        expression = self.entry.get()
        expression = expression.replace("²", "**2")

        if expression == "":
            return

        try:
            open_brackets = expression.count("(")
            close_brackets = expression.count(")")

            expression += ")" * (open_brackets - close_brackets)

            result = self.parser.parse(expression)

            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))

        except (ValueError, TypeError, OverflowError) as error:
            messagebox.showerror(
                "Calculation Error",
                str(error)
            )

    def clear(self):
        self.entry.delete(0, tk.END)

    def delete(self):

        current_value = self.entry.get()

        self.entry.delete(0, tk.END)
        self.entry.insert(0, current_value[:-1])

    def toggle_angle_mode(self):

        if self.angle_mode == "DEG":
            self.angle_mode = "RAD"
        else:
            self.angle_mode = "DEG"

        self.parser.angle_mode = self.angle_mode

        print("Angle Mode:", self.angle_mode)

    def create_interface(self):

        vcmd = (
            self.window.register(self.validate_number),
            "%P"
        )

        self.entry = tk.Entry(
            self.window,
            font=("Arial", 22, "bold"),
            justify="right",
            bg="#1C2541",
            fg="white",
            insertbackground="white",
            validate="key",
            validatecommand=vcmd
        )

        self.entry.grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=10,
            pady=10,
            ipady=20
        )

        buttons = [
            ["C", "DEL", "(", ")"],
            ["!", "%", "DEG", "RAD"],
            ["sqrt", "sin", "cos", "tan"],
            ["log", "ln", "pi", "e"],
            ["x²", "x³", "^", "1/x"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "*"],
            ["0", ".", "/", "="]
        ]

        for col in range(4):
            self.window.grid_columnconfigure(
                col,
                weight=1,
                uniform="buttons"
            )

        for row in range(11):
            self.window.grid_rowconfigure(
                row,
                weight=1
            )

        for row_index, row in enumerate(buttons, start=1):

            for col_index, text in enumerate(row):

                button = self.create_button(text)

                if text == "=":
                    button.config(command=self.calculate_result)

                elif text == "C":
                    button.config(command=self.clear)

                elif text == "DEL":
                    button.config(command=self.delete)

                elif text in ["DEG", "RAD"]:
                    button.config(command=self.toggle_angle_mode)

                else:
                    button.config(
                        command=lambda value=text: self.add_to_entry(value)
                    )

                button.grid(
                    row=row_index,
                    column=col_index,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

        # Plot Button
        plot_button = self.create_button("Plot")
        plot_button.config(command=self.open_plotter)

        plot_button.grid(
            row=10,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=4,
            pady=4
        )

    def open_plotter(self):
        self.plotter.open_window()