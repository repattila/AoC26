import unittest
import aoc26_07_1
import aoc26_07_2

class TestPositions(unittest.TestCase):

    def test_location_at(self):
        locations = aoc26_07_1.read_input("example1.txt")

        self.assertEqual(aoc26_07_1.get_pos(locations, "A"), (10606, 13707))

    def test_location_from(self):
        locations = aoc26_07_1.read_input("example1.txt")

        self.assertEqual(aoc26_07_1.get_pos(locations, "B"), (10623, 13546))

    def test_location_between(self):
        locations = aoc26_07_1.read_input("example1.txt")

        self.assertEqual(aoc26_07_1.get_pos(locations, "H"), (10492, 13797))

    def test_location_extend(self):
        locations = aoc26_07_2.read_input("example1.txt")
        locations = aoc26_07_2.extend_locations(locations)

        loc = locations["J"]
        if isinstance(loc, aoc26_07_2.From):
            self.assertEqual(loc.pos, (-11, 40))
        else:
            self.assertFalse

if __name__ == '__main__':
    unittest.main()