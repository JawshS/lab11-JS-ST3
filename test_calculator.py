# https://github.com/JawshS/lab11-JS-ST3.git
# Partner 1: Sorihya Thessier
# Partner 2: Joshua Stanford

import unittest
from calculator import *

class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2,2),4)
        self.assertEqual(add( -2,-2 ),-4)
        self.assertEqual(add(0,0),0)


    def test_subtract(self): # 3 assertions
        self.assertEqual(subtract(5,7),-2)
        self.assertEqual(subtract(0,0),0)
        self.assertEqual(subtract(-7,-3),-4)

    def test_multiply(self):
        self.assertEqual(mul(2,3),6)
        self.assertEqual(mul(-2,3),-6)
        self.assertEqual(mul(0,5),0)

    def test_divide(self):
        self.assertEqual(div(2,10),5)
        self.assertEqual(div(5,25),5)
        self.assertEqual(div(-2,10),-5)

    ######## Partner 2
    def test_divide_by_zero(self): # 1 assertion
        with self.assertRaises(ZeroDivisionError):
            div(0,5)

    def test_logarithm(self): # 3 assertions
        self.assertAlmostEqual(logarithm(2,8),3)
        self.assertAlmostEqual(logarithm(10, 100), 2)
        self.assertAlmostEqual(logarithm(17, 1), 0)

    def test_log_invalid_base(self): # 1 assertion
        with self.assertRaises(ValueError):
            logarithm(0,5)
    
    ######## Partner 1
    def test_log_invalid_argument(self):
       with self.assertRaises(ValueError):
           logarithm(2,-8)

    def test_hypotenuse(self):
        self.assertEqual(hypotenuse(3,4),5)
        self.assertEqual(hypotenuse(5,12),13)
        self.assertEqual(hypotenuse(-3,4),5)

    def test_sqrt(self):
        self.assertEqual(square_root(25),5)
        self.assertEqual(square_root(0),0)

        with self.assertRaises(ValueError):
            square_root(-4)


# Do not touch this
if __name__ == "__main__":
    unittest.main()