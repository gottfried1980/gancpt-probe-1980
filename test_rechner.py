import unittest

from rechner import summe


class RechnerTest(unittest.TestCase):
    def test_summe(self):
        self.assertEqual(summe(2, 3), 5)


if __name__ == "__main__":
    unittest.main()
