import unittest
from phrases import solve

class TestMain(unittest.TestCase):
    def setUp(self):
        self.expectation = ["нажал кабан на баклажан", "рвал дед лавр", "азот калий и лактоза",
               "а собака боса", "тонет енот", "пуст суп"]
        self.phrases = ["нажал кабан на баклажан", "дом как комод", "рвал дед лавр", "азот калий и лактоза",
               "а собака боса", "тонет енот", "карман мрак", "пуст суп"]
    def test_solve(self):
        self.assertEqual(solve(self.phrases), self.expectation)