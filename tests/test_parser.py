import unittest
from lexer import tokenize
from parser import Parser

class TestParser(unittest.TestCase):
    def test_basic_assignment(self):
        tokens = tokenize("NAME <- 123")
        parser = Parser(tokens)
        xml = parser.parse()
        self.assertIn('<const name="NAME">123</const>', xml)

    def test_expression(self):
        tokens = tokenize("A <- 10\nB <- ^{A + 5}")
        parser = Parser(tokens)
        xml = parser.parse()
        self.assertIn('<const name="B">15</const>', xml)

    # Добавьте другие тесты: для массивов, max(), mod() и т.д.

if __name__ == '__main__':
    unittest.main()