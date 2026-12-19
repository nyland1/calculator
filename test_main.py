import unittest
from unittest.mock import patch
from main import calculate, read_number, main


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(8, "+", 4), 12)

    def test_subtract(self):
        self.assertEqual(calculate(3, "-", 8), -5)

    def test_multiply(self):
        for op in ("*", "×"):
            self.assertEqual(calculate(7, op, 3), 21)

    def test_divide(self):
        self.assertEqual(calculate(24, "/", 6), 4)

    def test_zero_divisor(self):
        with self.assertRaisesRegex(ValueError, "Делить на ноль"):
            calculate(24, "/", 0)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "?", 2)

    def test_decimal_separator(self):
        self.assertEqual(read_number("-2,5"), read_number("-2.5"))

    def test_bad_number(self):
        for text in ("", "abc", "inf", "nan"):
            with self.assertRaises(ValueError):
                read_number(text)

    def test_recovery(self):
        answers = ["24", "/", "0", "24", "/", "6", "q"]
        with patch("builtins.input", side_effect=answers), patch("builtins.print") as output:
            main()
            output.assert_any_call("Ошибка:", "Делить на ноль нельзя.")
            output.assert_any_call("24 / 6 = 4")


class HistoryTests(unittest.TestCase):
    def session(self, *answers):
        with patch("builtins.input", side_effect=answers), patch("builtins.print") as output:
            main()
        return [call.args[0] for call in output.call_args_list]

    def test_empty(self):
        self.assertIn("История пуста.", self.session("h", "q"))

    def test_order_and_errors(self):
        lines = self.session("8", "+", "4", "9", "/", "0", "7", "*", "3", "h", "q")
        self.assertEqual(lines[-3:], ["История вычислений:", "1. 8 + 4 = 12", "2. 7 * 3 = 21"])

    def test_repeated_view(self):
        lines = self.session("2", "+", "2", "h", "H", "q")
        self.assertEqual(lines.count("1. 2 + 2 = 4"), 2)
        self.assertNotIn("2. 2 + 2 = 4", lines)

    def test_reset_after_exit(self):
        self.session("1", "+", "2", "q")
        self.assertIn("История пуста.", self.session("h", "q"))


if __name__ == "__main__":
    unittest.main()
