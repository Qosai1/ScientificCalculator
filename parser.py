import ast
import operator
import math
import re

class CalculatorParser:

    def __init__(self):
        self.angle_mode = "DEG"
    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    FUNCTIONS = {
        "sqrt": math.sqrt,
        "log": math.log10,
        "ln": math.log,
        "factorial": math.factorial,
        "reciprocal": lambda x: 1 / x,
        "cube": lambda x: x ** 3
    }

    CONSTANTS = {
        "pi": math.pi,
        "e": math.e
    }

    def calculate_trig(self, function_name, value):

        if self.angle_mode == "DEG":
            value = math.radians(value)

        if function_name == "sin":
            return math.sin(value)

        elif function_name == "cos":
            return math.cos(value)

        elif function_name == "tan":
            return math.tan(value)

    def evaluate(self, node):

        # Handle numbers
        if isinstance(node, ast.Constant):

            if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
                raise ValueError("Only numbers are allowed")

            if not math.isfinite(node.value):
                raise ValueError("Number must be finite")

            return node.value

        # Handle constants
        elif isinstance(node, ast.Name):

            constant = self.CONSTANTS.get(node.id)

            if constant is None:
                raise ValueError("Unknown constant")

            return constant

        # Handle binary operations
        elif isinstance(node, ast.BinOp):

            left = self.evaluate(node.left)
            right = self.evaluate(node.right)

            operation = self.OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation")

            if isinstance(node.op, (ast.Div, ast.Mod)) and right == 0:
                raise ValueError("Cannot divide by zero")

            result = operation(left, right)

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError("Result is not finite")

            return result

        # Handle unary operations
        elif isinstance(node, ast.UnaryOp):

            operand = self.evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -operand

            elif isinstance(node.op, ast.UAdd):
                return +operand

            else:
                raise ValueError("Unsupported unary operation")

        # Handle mathematical functions
        elif isinstance(node, ast.Call):

            if not isinstance(node.func, ast.Name):
                raise ValueError("Unsupported function")

            function_name = node.func.id

            if function_name in ["sin", "cos", "tan"]:
                function = self.calculate_trig

            else:
                function = self.FUNCTIONS.get(function_name)

            if function is None:
                raise ValueError("Unsupported function")

            if len(node.args) != 1 or node.keywords:
                raise ValueError("Invalid number of arguments")

            argument = self.evaluate(node.args[0])

            if function_name in ["sin", "cos", "tan"]:
                result = self.calculate_trig(function_name, argument)
            else:
                result = function(argument)

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError("Result is not finite")

            return result

        else:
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

        except (SyntaxError, TypeError, ZeroDivisionError, ValueError, OverflowError) as error:
            raise ValueError(f"Invalid expression: {error}")


if __name__ == "__main__":
    parser = CalculatorParser()

    parser.angle_mode = "RAD"

    print(parser.parse("sin(30)"))