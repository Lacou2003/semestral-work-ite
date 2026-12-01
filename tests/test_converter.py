"""Tests for the currency converter."""

# unittest is Python's built-in testing tool
import unittest

# import the function we want to test
from src.converter import convert

# fixed test rates, so the results never change (no internet needed)
# CZK = Czech koruna, EUR = a 1-unit currency, JPY = a 100-unit currency
RATES = {"CZK": (1, 1.0), "EUR": (1, 24.335), "JPY": (100, 15.812)}


class TestConvert(unittest.TestCase):
    """Tests for convert."""

    def test_jpy_to_czk(self):
        """A 100-unit currency (JPY) is converted correctly to CZK."""
        # convert 5000 yen to koruna
        result = convert(5000, "JPY", "CZK", RATES)
        # expected: 5000 * 15.812 / 100 = 790.6
        self.assertEqual(result, 790.6)

    def test_same_currency(self):
        """Converting to the same currency returns the same amount."""
        # convert 100 euros to euros
        result = convert(100, "EUR", "EUR", RATES)
        # expected: the amount does not change
        self.assertEqual(result, 100)

    def test_eur_to_jpy(self):
        """Conversion between two foreign currencies goes through CZK."""
        # convert 100 euros to yen
        result = convert(100, "EUR", "JPY", RATES)
        # step 1: 100 * 24.335 / 1 = 2433.5 CZK
        # step 2: 2433.5 * 100 / 15.812 = 15390.21 JPY (rounded to 2 decimals)
        self.assertEqual(result, 15390.21)

    def test_negative_amount(self):
        """A negative amount raises ValueError."""
        # the code inside "with" MUST raise a ValueError, otherwise the test fails
        with self.assertRaises(ValueError):
            convert(-10, "EUR", "CZK", RATES)

    def test_zero_amount(self):
        """An amount of zero raises ValueError."""
        # 0 is the exact limit: the converter checks "amount <= 0"
        with self.assertRaises(ValueError):
            convert(0, "EUR", "CZK", RATES)

    def test_unknown_currency(self):
        """An unknown source or target currency raises ValueError."""
        # unknown source currency: "XYZ" is not in RATES
        with self.assertRaises(ValueError):
            convert(100, "XYZ", "CZK", RATES)
        # unknown target currency: "XYZ" is not in RATES
        with self.assertRaises(ValueError):
            convert(100, "EUR", "XYZ", RATES)