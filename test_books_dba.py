import unittest

from books_dba import get_all_years


class TestBooksDB(unittest.TestCase):
    def setUp(self):
        self.books = [
            (121, "Война и Мир", "Толстой", 2013),
            (1232, "Мастер и Маргарита", "Булгаков", 2016),
            (1234, "test", "qwerty", 2025),
            (3454, "Властелин Колец", "Толкин", 2001),
            (6456, "Анна Каренина", "Толстой", 2015),
            (123454, "Триумфальная Арка", "Ремарк", 1999),
            (123456, "Хоббит", "Толкин", 2000),
        ]


    def test_get_all_years(self):
        expected = [2025,2000,2013,2016,1999,2001,2015]
        actual = get_all_years()
        self.assertEqual(expected, actual)

if __name__ == "__main__":
    unittest.main()
