
import unittest
from interface import CalculatorUI


class TestCalculatorValidation(unittest.TestCase):

    def setUp(self):
        self.calculator = CalculatorUI.__new__(CalculatorUI)

    def test_valid_functions(self):

        valid_cases = [
            "sin(90)",
            "cos(60)",
            "tan(45)",
            "sqrt(25)",
            "log(100)",
            "ln(10)",
            "sin(30)+cos(60)",
            "5+sin(90)",
            "5*sin(90)",
            "2+sqrt(25)"
        ]

        invalid_cases = [
            "5sin(90)",
            "2cos(60)",
            "3tan(45)",
            "10sqrt(25)",
            "100log(10)",
            "5ln(10)",
            "25sin(30)",
            "12sqrt(4)"
        ]

        for expression in valid_cases:
            with self.subTest(expression=expression):
                self.assertTrue(
                    self.calculator.valid_functions(expression)
                )

        for expression in invalid_cases:
            with self.subTest(expression=expression):
                self.assertFalse(
                    self.calculator.valid_functions(expression)
                )

    def test_valid_decimals(self):

        valid_cases = [
            "5",
            "5.5",
            "12.25+3.5",
            "10/2.5",
            "0.5",
            "100+200"
        ]

        invalid_cases = [
            "5.5.5",
            "1.2.3",
            "10.5+2.3.4",
            "1..5",
            "5.2.1+3"
        ]

        for expression in valid_cases:
            with self.subTest(expression=expression):
                self.assertTrue(
                    self.calculator.valid_decimals(expression)
                )

        for expression in invalid_cases:
            with self.subTest(expression=expression):
                self.assertFalse(
                    self.calculator.valid_decimals(expression)
                )

    def test_valid_operators(self):

        valid_cases = [
            "5+3",
            "10-5",
            "4*2",
            "10/2",
            "5+3*2",
            "5--3",
            "5*-3",
            "5/-3",
            "5**2",
            "2**3"
        ]

        invalid_cases = [
            "5++3",
            "5*/3",
            "5/*3",
            "5+*3",
            "5//2",
            "5***2",
            "5%*2"
        ]

        for expression in valid_cases:
            with self.subTest(expression=expression):
                self.assertTrue(
                    self.calculator.valid_operators(expression)
                )

        for expression in invalid_cases:
            with self.subTest(expression=expression):
                self.assertFalse(
                    self.calculator.valid_operators(expression)
                )

    def test_valid_brackets(self):

        valid_cases = [
            "(5+3)",
            "((5+3))",
            "5+(3*2)",
            "sin(90)",
            "sqrt(25)",
            "((5+3)*2)",
            "sin((30+60))",
            "(",
            "(5+3",
            "((5+3)",
            "sin(",
            "5+sin("
        ]

        invalid_cases = [
            "5(3+2)",
            "(3+2)5",
            ")5+3(",
            "(5+3))",
            "5+3)",
            "2(5+3)",
            "(5+3)2"
        ]

        for expression in valid_cases:
            with self.subTest(expression=expression):
                self.assertTrue(
                    self.calculator.valid_brackets(expression)
                )

        for expression in invalid_cases:
            with self.subTest(expression=expression):
                self.assertFalse(
                    self.calculator.valid_brackets(expression)
                )

    def test_validate_number(self):

        # Valid keyboard inputs (digits and symbols only)
        valid_cases = [
            "",
            "5",
            "123",
            "5+3",
            "10/2",
            "(5+3)*2",
            "2**3",
            "(5+3"
        ]

        # Invalid keyboard inputs (letters are not allowed)
        invalid_cases = [
            "sin(90)",
            "sqrt(25)",
            "5+sin(90)",
            "5*sin(90)",
            "pi*2",
            "sin(",
            "5+sin(",
            "5sin(90)",
            "2cos(60)",
            "3sqrt(25)",
            "1.2.3",
            "5++3",
            "5*/3",
            "5(3+2)",
            "(3+2)5",
            ")5+3(",
            "5***2",
            "!5",
            "%5",
            "5@3"
        ]

        for expression in valid_cases:
            with self.subTest(expression=expression):
                self.assertTrue(
                    self.calculator.validate_number(expression)
                )

        for expression in invalid_cases:
            with self.subTest(expression=expression):
                self.assertFalse(
                    self.calculator.validate_number(expression)
                )

    def test_input_length(self):

        self.assertTrue(
            self.calculator.validate_number("1" * 200)
        )

        self.assertFalse(
            self.calculator.validate_number("1" * 201)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
