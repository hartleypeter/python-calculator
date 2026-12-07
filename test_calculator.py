import math
import unittest

from calculator import CalculatorError, evaluate, format_result


class TestBasicOperations(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(evaluate("2 + 3"), 5)

    def test_subtraction(self):
        self.assertEqual(evaluate("10 - 4"), 6)

    def test_multiplication(self):
        self.assertEqual(evaluate("6 * 7"), 42)

    def test_division(self):
        self.assertAlmostEqual(evaluate("10 / 4"), 2.5)

    def test_floor_division_and_modulo(self):
        self.assertEqual(evaluate("7 // 2"), 3)
        self.assertEqual(evaluate("10 % 3"), 1)

    def test_power(self):
        self.assertEqual(evaluate("2 ** 10"), 1024)

    def test_operator_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)

    def test_parentheses(self):
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)

    def test_negative_numbers(self):
        self.assertEqual(evaluate("-5 + 2"), -3)

    def test_decimals(self):
        self.assertAlmostEqual(evaluate("1.5 * 4"), 6.0)


class TestFunctionsAndConstants(unittest.TestCase):
    def test_sqrt(self):
        self.assertEqual(evaluate("sqrt(16)"), 4)

    def test_abs(self):
        self.assertEqual(evaluate("abs(-7)"), 7)

    def test_round(self):
        self.assertAlmostEqual(evaluate("round(2.567, 2)"), 2.57)

    def test_min_max(self):
        self.assertEqual(evaluate("min(4, 9, 2)"), 2)
        self.assertEqual(evaluate("max(4, 9, 2)"), 9)

    def test_constants(self):
        self.assertAlmostEqual(evaluate("pi"), math.pi)
        self.assertAlmostEqual(evaluate("2 * pi"), 2 * math.pi)

    def test_ans_variable(self):
        self.assertEqual(evaluate("ans * 2", {"ans": 21}), 42)


class TestErrors(unittest.TestCase):
    def test_divide_by_zero(self):
        with self.assertRaises(CalculatorError):
            evaluate("5 / 0")

    def test_empty_expression(self):
        with self.assertRaises(CalculatorError):
            evaluate("   ")

    def test_bad_syntax(self):
        with self.assertRaises(CalculatorError):
            evaluate("2 +")

    def test_unknown_name(self):
        with self.assertRaises(CalculatorError):
            evaluate("foo + 1")

    def test_unknown_function(self):
        with self.assertRaises(CalculatorError):
            evaluate("hack(1)")

    def test_blocks_code_injection(self):
        with self.assertRaises(CalculatorError):
            evaluate("__import__('os').system('echo hi')")

    def test_blocks_strings(self):
        with self.assertRaises(CalculatorError):
            evaluate("'a' * 3")

    def test_sqrt_of_negative(self):
        with self.assertRaises(CalculatorError):
            evaluate("sqrt(-1)")

    def test_complex_result(self):
        with self.assertRaises(CalculatorError):
            evaluate("(-8) ** 0.5")

    def test_huge_power(self):
        with self.assertRaises(CalculatorError):
            evaluate("9 ** 9 ** 9")


class TestFormatting(unittest.TestCase):
    def test_whole_float_shows_as_int(self):
        self.assertEqual(format_result(5.0), "5")

    def test_float_noise_is_trimmed(self):
        self.assertEqual(format_result(0.1 + 0.2), "0.3")

    def test_normal_decimal(self):
        self.assertEqual(format_result(2.5), "2.5")


if __name__ == "__main__":
    unittest.main()
