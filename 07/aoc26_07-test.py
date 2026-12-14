import unittest
import aoc26_07

class TestPositions(unittest.TestCase):

    def test_location_at(self):
        locations = aoc26_07.read_input("example1.txt")

        self.assertEqual(aoc26_07.get_pos(locations, "A"), (10606, 13707))

    def test_location_from(self):
        locations = aoc26_07.read_input("example1.txt")

        self.assertEqual(aoc26_07.get_pos(locations, "B"), (10623, 13546))

    def test_location_between(self):
            locations = aoc26_07.read_input("example1.txt")
    
            self.assertEqual(aoc26_07.get_pos(locations, "H"), (10492, 13797))

if __name__ == '__main__':
    unittest.main()