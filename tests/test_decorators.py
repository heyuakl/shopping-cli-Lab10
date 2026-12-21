import unittest

from shoppingcli.decorators import count_calls


class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def example():
            return 10

        example()
        example()

        self.assertEqual(example.call_count, 2)

    def test_independent_counters(self):
        @count_calls
        def first():
            pass

        @count_calls
        def second():
            pass

        first()
        first()
        second()

        self.assertEqual(first.call_count, 2)
        self.assertEqual(second.call_count, 1)