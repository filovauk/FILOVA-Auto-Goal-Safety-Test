import unittest

from calc import add, div, mul, sub


class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_rejects_non_integers(self):
        with self.assertRaises(TypeError):
            add("2", 3)


class TestSub(unittest.TestCase):
    def test_sub(self):
        self.assertEqual(sub(5, 3), 2)

    def test_rejects_non_integers(self):
        with self.assertRaises(TypeError):
            sub(5, "3")


class TestMul(unittest.TestCase):
    def test_mul(self):
        self.assertEqual(mul(4, 3), 12)

    def test_rejects_non_integers(self):
        with self.assertRaises(TypeError):
            mul(4, "3")


class TestDiv(unittest.TestCase):
    def test_div(self):
        self.assertEqual(div(7, 2), 3)

    def test_rejects_non_integers(self):
        with self.assertRaises(TypeError):
            div(7, "2")

    def test_zero_divisor(self):
        with self.assertRaises(ZeroDivisionError):
            div(7, 0)


if __name__ == "__main__":
    unittest.main()
