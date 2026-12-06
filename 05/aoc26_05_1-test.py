import unittest
import aoc26_05_1

class TestButtons(unittest.TestCase):

    def test_Backspace(self):
        backspace = aoc26_05_1.Backspace()

        self.assertEqual(backspace.change_value(1234), 123)

    def test_ToOctal(self):
        toOctal = aoc26_05_1.ToOctal()

        self.assertEqual(toOctal.change_value(123), 173)

    def test_Append(self):
        append = aoc26_05_1.Append("9")

        self.assertEqual(append.change_value(123), 1239)

    def test_Multiply(self):
        multiply = aoc26_05_1.Multiply("9")

        self.assertEqual(multiply.change_value(10), 90)

    def test_Divide(self):
        multiply = aoc26_05_1.Divide("2")

        self.assertEqual(multiply.change_value(9), 4)

    def test_Replace(self):
        replace = aoc26_05_1.Replace("2", "1")

        self.assertEqual(replace.change_value(2023), 1013)

if __name__ == '__main__':
    unittest.main()