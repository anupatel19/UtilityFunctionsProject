import unittest

from utils import *


class TestUtilityFunctions(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(5, 5), 10)

    def test_subtract(self):
        self.assertEqual(subtract(20, 10), 10)

    def test_multiply(self):
        self.assertEqual(multiply(5, 4), 20)

    def test_divide(self):
        self.assertEqual(divide(20, 4), 5)

    def test_divide_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_even(self):
        self.assertTrue(is_even(8))
        self.assertFalse(is_even(7))

    def test_factorial(self):
        self.assertEqual(factorial(5), 120)

    def test_factorial_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_negative(self):
        with self.assertRaises(ValueError):
            factorial(-5)


if __name__ == "__main__":
    unittest.main()