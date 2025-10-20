import unittest
from admin import solve



class TestMain(unittest.TestCase):
    def setUp(self):
        self.models = ['480 ГБ 2.5" SATA накопитель Kingston A400', '500 ГБ 2.5" SATA накопитель Samsung 870 EVO',
                  '480 ГБ 2.5" SATA накопитель ADATA SU650', '240 ГБ 2.5" SATA накопитель ADATA SU650',
                  '250 ГБ 2.5" SATA накопитель Samsung 870 EVO', '256 ГБ 2.5" SATA накопитель Apacer AS350 PANTHER',
                  '480 ГБ 2.5" SATA накопитель WD Green', '500 ГБ 2.5" SATA накопитель WD Red SA500']
        self.available = [1, 1, 1, 1, 0, 1, 1, 0]
        self.manufacturers = ['Intel', 'Samsung', 'WD']
        self.expectation = (['500 ГБ 2.5" SATA накопитель Samsung 870 EVO', '480 ГБ 2.5" SATA накопитель WD Green'], 2)

    def test_solve(self):
        self.assertEqual(solve(self.models, self.available, self.manufacturers), self.expectation)