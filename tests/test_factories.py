import unittest

from shoppingcli.factories import discount, filter, tax

class TestFactories(unittest.TestCase):

    def setUp(self):
        self.products = [
            {
                "name": "Телефон",
                "category": "Электроника",
                "price": 1000
            },
            {
                "name": "Футболка",
                "category": "Одежда",
                "price": 500
            }
        ]

    def test_discount(self):
        result = discount(10)(self.products)
        self.assertEqual(result[0]["price"], 900)

    def test_filter(self):
        result = filter("Одежда")(self.products)
        self.assertEqual(len(result), 1)

    def test_tax(self):
        result = tax(0.2)(self.products)
        self.assertEqual(result[0]["price"], 1200)

    def test_pipeline(self):
        operations = [
            discount(10),
            filter("Одежда")
        ]
        from shoppingcli.factories import create_pipeline

        result = create_pipeline(operations)(self.products)
        self.assertEqual(len(result), 1)