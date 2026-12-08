
import tkinter as tk
from tkinter import messagebox
from parser import CalculatorParser
import string


class CalculatorUI:

    def __init__(self, window):

        self.window = window

        self.window.title("Scientific Calculator")
        self.window.geometry("500x650")
        self.window.configure(bg="#0B132B")
        self.window.minsize(400, 550)

        self.create_interface()

        self.parser = CalculatorParser()
        self.angle_mode = "DEG"

    def create_button(self, text):

        bg_color = "#1E201E"

        if text in ["C", "DEL","(",")"]:
            bg_color = "#3C3D37"

        elif text in [ "^", "x²", "x³", "1/x"]:
            bg_color = "#3C3D37"

        elif text in ["+", "-", "*", "/","="]:
            bg_color = "#3C3D37"

        elif text in ["sqrt", "sin", "cos", "tan", "log", "ln", "pi", "e","!", "%", "DEG", "RAD"]:
            bg_color = "#697565"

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

        allowed_characters = (
                string.digits
                + string.ascii_letters
                + + "+-*/%.()! "
        )

        for char in value:
            if char not in allowed_characters:
                return False

        if "***" in value:
            return False

        number_part = ""

        for char in value:

            if char.isdigit() or char == ".":
                number_part += char

            else:
                if number_part.count(".") > 1:
                    return False

                number_part = ""

        if number_part.count(".") > 1:
            return False
        for i in range(len(value) - 1):

            current = value[i]
            next_char = value[i + 1]

            if current in "+-*/%" and next_char in "+-*/%":

                if current == "*" and next_char == "*":
                    continue

                if next_char == "-" and (
                        i == 0 or value[i - 1] == "("
                ):
                    continue

                return False

        open_brackets = 0

        for char in value:

            if char == "(":
                open_brackets += 1

            elif char == ")":
                open_brackets -= 1

                if open_brackets < 0:
                    return False

        return True

    def add_to_entry(self, value):

        if value in ["sqrt", "sin", "cos", "tan", "log", "ln"]:
            self.entry.insert(tk.END, value + "(")

        elif value == "^":
            self.entry.insert(tk.END, "**")

        elif value == "x²":
            self.entry.insert(tk.END, "**2")

        elif value == "1/x":
            self.entry.insert(tk.END, "reciprocal(")

        elif value == "x³":
            self.entry.insert(tk.END, "cube(")

        else:
            self.entry.insert(tk.END, value)

    def calculate_result(self):

        expression = self.entry.get()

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

        # Configure validation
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

        # Buttons layout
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

        # Configure columns
        for col in range(4):
            self.window.grid_columnconfigure(
                col,
                weight=1,
                uniform="buttons"
            )

        # Configure rows
        for row in range(9):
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

                elif text == "+/-":
                    button.config(command=self.change_sign)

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