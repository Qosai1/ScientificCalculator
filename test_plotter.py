
import unittest
import math

from parser import CalculatorParser


class TestPlotFunctions(unittest.TestCase):

    def setUp(self):
        self.parser = CalculatorParser()


    def test_quadratic_with_negative_x(self):
        self.assertEqual(
            self.parser.parse("x**2 - 4*x + 3", x=-2), 15
        )

    def test_cubic_with_negative_x(self):
        self.assertEqual(
            self.parser.parse("x**3 + 2*x**2 - x", x=-2), 2
        )

    def test_nested_parentheses(self):
        self.assertEqual(
            self.parser.parse("(x+2)*(x-3)", x=5), 14
        )

    def test_operator_precedence(self):
        self.assertEqual(
            self.parser.parse("2*x**2 + 3*x", x=2), 14
        )

    def test_negative_power(self):
        self.assertAlmostEqual(
            self.parser.parse("x**-2", x=2), 0.25
        )


    def test_sin_pi(self):
        self.parser.angle_mode = "RAD"
        self.assertAlmostEqual(
            self.parser.parse("sin(pi)", x=0), 0, places=10
        )

    def test_cos_pi(self):
        self.parser.angle_mode = "RAD"
        self.assertAlmostEqual(
            self.parser.parse("cos(pi)", x=0), -1
        )

    def test_sin_cos_combination(self):
        self.parser.angle_mode = "RAD"
        result = self.parser.parse("sin(x)**2 + cos(x)**2", x=1)
        self.assertAlmostEqual(result, 1)

    def test_tan(self):
        self.parser.angle_mode = "RAD"
        self.assertAlmostEqual(
            self.parser.parse("tan(pi/4)", x=0), 1
        )

    # Root and Logarithmic Functions

    def test_sqrt_expression(self):
        self.assertEqual(
            self.parser.parse("sqrt(x**2)", x=-5), 5
        )

    def test_log_expression(self):
        self.assertAlmostEqual(
            self.parser.parse("log(x**2)", x=10), 2
        )

    def test_ln_expression(self):
        self.assertAlmostEqual(
            self.parser.parse("ln(x**2)", x=math.e), 2
        )

    # Constants

    def test_pi_constant(self):
        self.assertAlmostEqual(
            self.parser.parse("pi*x", x=2), 2 * math.pi
        )

    def test_e_constant(self):
        self.assertAlmostEqual(
            self.parser.parse("e*x", x=3), 3 * math.e
        )

    # Rational Functions

    def test_rational_function(self):
        self.assertAlmostEqual(
            self.parser.parse("(x**2 - 1)/(x - 1)", x=2), 3
        )

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            self.parser.parse("1/x", x=0)

    # Invalid Mathematical Domains

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            self.parser.parse("sqrt(x)", x=-1)

    def test_log_zero(self):
        with self.assertRaises(ValueError):
            self.parser.parse("log(x)", x=0)

    def test_log_negative(self):
        with self.assertRaises(ValueError):
            self.parser.parse("log(x)", x=-5)

    # Invalid Functions

    def test_unknown_function(self):
        with self.assertRaises(ValueError):
            self.parser.parse("unknown(x)", x=2)

    def test_unsupported_function(self):
        with self.assertRaises(ValueError):
            self.parser.parse("abs(x)", x=-3)

    def test_function_without_argument(self):
        with self.assertRaises(ValueError):
            self.parser.parse("sqrt()", x=3)

    def test_function_with_multiple_arguments(self):
        with self.assertRaises(ValueError):
            self.parser.parse("sqrt(x, 2)", x=3)

    # Invalid Expressions

    def test_unknown_variable(self):
        with self.assertRaises(ValueError):
            self.parser.parse("y**2", x=2)

    def test_missing_parenthesis(self):
        with self.assertRaises(ValueError):
            self.parser.parse("(x+2", x=3)

    def test_extra_parenthesis(self):
        with self.assertRaises(ValueError):
            self.parser.parse("x+2)", x=3)

    def test_missing_operand(self):
        with self.assertRaises(ValueError):
            self.parser.parse("x+", x=3)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            self.parser.parse("x**", x=3)

    def test_empty_expression(self):
        with self.assertRaises(ValueError):
            self.parser.parse("", x=3)


    # Random Characters and Invalid Text

    def test_random_letters(self):
        with self.assertRaises(ValueError):
            self.parser.parse("abcxyz", x=2)

    def test_random_symbols(self):
        with self.assertRaises(ValueError):
            self.parser.parse("@#$%", x=2)

    def test_mixed_letters_and_numbers(self):
        with self.assertRaises(ValueError):
            self.parser.parse("abc123", x=2)

    def test_random_text(self):
        with self.assertRaises(ValueError):
            self.parser.parse("hello world", x=2)

    def test_unsupported_characters(self):
        with self.assertRaises(ValueError):
            self.parser.parse("x@5", x=2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
