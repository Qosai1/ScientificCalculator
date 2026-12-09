
import ast
import operator
import math
import re


class CalculatorParser:

    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    CONSTANTS = {
        "pi": math.pi,
        "e": math.e
    }

    def __init__(self):
        self.angle_mode = "DEG"

        self.functions = {
            "sqrt": math.sqrt,
            "log": math.log10,
            "ln": math.log,
            "factorial": math.factorial,
            "reciprocal": lambda x: 1 / x,
            "cube": lambda x: x ** 3,
            "sin": lambda x: self.trig(math.sin, x),
            "cos": lambda x: self.trig(math.cos, x),
            "tan": lambda x: self.trig(math.tan, x)
        }

    def trig(self, function, value):

        if self.angle_mode == "DEG":
            value = math.radians(value)

        return function(value)

    def evaluate(self, node):

        if isinstance(node, ast.Constant):

            if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
                raise ValueError("Only numbers are allowed")

            return node.value

        elif isinstance(node, ast.Name):

            constant = self.CONSTANTS.get(node.id)

            if constant is None:
                raise ValueError("Unknown constant")

            return constant

        elif isinstance(node, ast.BinOp):

            left = self.evaluate(node.left)
            right = self.evaluate(node.right)

            operation = self.OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation")

            if isinstance(node.op, (ast.Div, ast.Mod)) and right == 0:
                raise ValueError("Cannot divide by zero")

            return operation(left, right)

        elif isinstance(node, ast.UnaryOp):

            operand = self.evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -operand

            elif isinstance(node.op, ast.UAdd):
                return operand

            raise ValueError("Unsupported unary operation")

        elif isinstance(node, ast.Call):

            if not isinstance(node.func, ast.Name):
                raise ValueError("Unsupported function")

            if len(node.args) != 1 or node.keywords:
                raise ValueError("Invalid number of arguments")

            function = self.functions.get(node.func.id)

            if function is None:
                raise ValueError("Unsupported function")

            argument = self.evaluate(node.args[0])

            return function(argument)

        raise ValueError("Invalid expression")

    def parse(self, expression):

        try:

            if len(expression) > 200:
                raise ValueError("Expression is too long")

            expression = re.sub(
                r'(\d+|\([^()]*\))!',
                r'factorial(\1)',
                expression
            )

            tree = ast.parse(expression, mode="eval")

            return self.evaluate(tree.body)

        except (SyntaxError, TypeError, ZeroDivisionError,
                ValueError, OverflowError) as error:

            raise ValueError(f"Invalid expression: {error}")
