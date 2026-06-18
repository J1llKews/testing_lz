import math as m
import unittest
import test_for_program as t_f_p

class TestArea(unittest.TestCase):
    def test_integer_positive_numbers(self):
        self.assertEqual(t_f_p.equalize(m.e), 0)

    def test_integer_negative_numbers_and_zero(self):
        self.assertEqual(t_f_p.equalize(-2), "Number can't be below 0")

    def test_one(self):
        self.assertEqual(t_f_p.equalize(1), "Number can't be equal to 1")

    def test_numbers_between_0_and_1(self):
        self.assertEqual(t_f_p.equalize(0.1), "First result can't be below 0")

    def test_error_input(self):
        with self.assertRaises(TypeError):
            t_f_p.equalize("bggg")
            t_f_p.equalize("")
            
if __name__ == "__main__":
    unittest.main()