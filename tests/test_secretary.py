import unittest
from secretary import get_name, get_directory, add


class TestMain(unittest.TestCase):

    def test_get_name_Pavlov(self):
        self.assertEqual(get_name("10006"),'Аристарх Павлов')
    def test_get_directory(self):
        self.assertEqual(get_directory("11-2"), '1')
    def test_get_non(self):
        self.assertEqual(get_name("101"),'Документ не найден')
    add('international passport', '311 020203', 'Александр Пушкин', 3)
    def test_get_new_directory(self):
        self.assertEqual(get_directory("311 020203"),'3')
    def test_get_name_Pushkin(self):
        self.assertEqual(get_name("311 020203"),'Александр Пушкин')
    def test_get_non_directory(self):
        self.assertEqual(get_directory("311 020204"),'Полки с таким документом не найдено')