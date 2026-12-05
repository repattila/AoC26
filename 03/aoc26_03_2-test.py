import unittest
import aoc26_03_2

class TestSolution(unittest.TestCase):

    def test_example1(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example1.txt"), 1)

    def test_example2(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example2.txt"), 1)

    def test_example3(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example3.txt"), 1)

    def test_example4(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example4.txt"), 1)

    def test_example5(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example5.txt"), 6)

    def test_example6(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example6.txt"), 6)

    def test_example7(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example7.txt"), 5)

    def test_example8(self):
        self.assertEqual(aoc26_03_2.solve_03_2("example8.txt"), 196)

if __name__ == '__main__':
    unittest.main()
