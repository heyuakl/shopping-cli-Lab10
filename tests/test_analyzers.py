import unittest

from shoppingcli.analyzers import ShoppingCart
from shoppingcli.factories import discount


class TestAnalyzer(unittest.TestCase):

    def setUp(self):
        self.products = [
            {"name": "Телефон", "category": "Электроника", "price": 1000}
        ]

    def test_len(self):
        cart = ShoppingCart(self.products)
        self.assertEqual(len(cart), 1)

    def test_history(self):
        cart = ShoppingCart(self.products)
        operation = discount(10)

        cart(operation)

        self.assertEqual(cart.history(), ["apply_disc"])