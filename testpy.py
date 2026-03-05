import unittest
from sum import sums

class TestSums(unittest.TestCase):
    def test_sums_ints(self):
        self.assertEqual(sums(2, 3), 5)
        self.assertEqual(sums(-1, 1), 0)
        self.assertEqual(sums(0, 0), 0)

    def test_sums_strings(self):
        self.assertEqual(sums("Hello, ", "world!"), "Hello, world!")
        self.assertEqual(sums("foo", "bar"), "foobar")
        self.assertEqual(sums("", "test"), "test")

if __name__ == '__main__':
    unittest.main()
