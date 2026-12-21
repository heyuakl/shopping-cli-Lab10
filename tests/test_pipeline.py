import unittest

from shoppingcli.pipeline import CheckoutPipeline
from shoppingcli.factories import discount, tax


class TestPipeline(unittest.TestCase):

    def setUp(self):
        self.products = [
            {"name": "Телефон", "category": "Электроника", "price": 1000}
        ]

    def test_len(self):
        pipeline = CheckoutPipeline([
            discount(10),
            tax(0.2)
        ])

        self.assertEqual(len(pipeline), 2)

    def test_process(self):
        pipeline = CheckoutPipeline([
            discount(10),
            tax(0.2)
        ])

        result = pipeline.process(self.products)

        self.assertEqual(result[0]["price"], 1080)