import unittest
import aoc26_09_1

class TestPCBFix(unittest.TestCase):

    def test_check_damaged(self):
        field = aoc26_09_1.read_input("example2.txt")

        self.assertEqual(aoc26_09_1.check_damaged((0, 0), field), 'F')
        self.assertEqual(aoc26_09_1.check_damaged((0, 2), field), '7')
        self.assertEqual(aoc26_09_1.check_damaged((5, 5), field), 'J')
        self.assertEqual(aoc26_09_1.check_damaged((3, 1), field), '-')
        self.assertEqual(aoc26_09_1.check_damaged((3, 4), field), 'L')
        self.assertEqual(aoc26_09_1.check_damaged((4, 2), field), '|')

if __name__ == '__main__':
    unittest.main()