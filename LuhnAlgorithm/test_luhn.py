import unittest

from luhn import check_luhn

class LuhnTests(unittest.TestCase):
    def test_passing_checksum(self):
        self.assertTrue(check_luhn("4242424242424242"))

    def test_original_example(self):
        self.assertFalse(check_luhn("1234123412341234"))

    def test_subtract_nine(self):
        self.assertTrue(check_luhn("5000000000000009"))

    def test_persian_digits(self):
        self.assertTrue(check_luhn("۴۲۴۲۴۲۴۲۴۲۴۲۴۲۴۲"))

    def test_bad_format(self):
        for value in ("", "1" * 15, "1" * 17, "1" * 15 + "x", "1" * 15 + " "):
            with self.subTest(value=value), self.assertRaises(ValueError):
                check_luhn(value)

    def test_all_single_digit_changes(self):
        original = "4242424242424242"
        for i, old in enumerate(original):
            for new in "0123456789":
                if new != old:
                    changed = original[:i] + new + original[i + 1:]
                    self.assertFalse(check_luhn(changed), changed)

    def test_undetected_swap(self):
        self.assertTrue(check_luhn("0900000000000001"))
        self.assertTrue(check_luhn("9000000000000001"))