from lexer import tokenize
from evaluator import evaluate_expression
import xml.etree.ElementTree as ET


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.context = {}  # Словарь для хранения значений констант

    def parse(self):
        """Основной метод для разбора всего текста."""
        root = ET.Element("config")
        while self.current_token()[0] != 'EOF':
            if self.current_token()[0] == 'NAME':
                self.parse_statement(root)
            else:
                raise SyntaxError(f"Ожидалось имя, получено: {self.current_token()}")
        return ET.tostring(root, encoding='unicode')

    def current_token(self):
        return self.tokens[self.pos]

    def consume(self, expected_type):
        if self.current_token()[0] == expected_type:
            self.pos += 1
        else:
            raise SyntaxError(f"Ожидался токен {expected_type}, получен {self.current_token()}")

    def parse_statement(self, parent):
        """Разбирает одно объявление: имя <- значение."""
        name = self.current_token()[1]
        self.consume('NAME')
        self.consume('ASSIGN')

        value_element = ET.SubElement(parent, "const", name=name)
        value = self.parse_value()
        value_element.text = value
        self.context[name] = value

    def parse_value(self):
        """Разбирает значение (число, массив или выражение)."""
        token_type, token_value = self.current_token()

        if token_type == 'NUMBER':
            self.consume('NUMBER')
            return token_value
        elif token_type == 'KEYWORD' and token_value == 'list':
            return self.parse_list()
        elif token_type == 'LBRACE':  # Начало вычисляемого выражения
            self.consume('LBRACE')
            # Собираем выражение до закрывающей скобки
            expr_parts = []
            while self.current_token()[0] != 'RBRACE':
                expr_parts.append(self.current_token()[1])
                self.pos += 1
            self.consume('RBRACE')
            expr_str = ' '.join(expr_parts)
            return evaluate_expression(expr_str, self.context)
        else:
            raise SyntaxError(f"Неожиданный токен: {self.current_token()}")

    def parse_list(self):
        """Разбирает массив (list ...)."""
        self.consume('KEYWORD')  # 'list'
        self.consume('LPAREN')
        list_elem = ET.Element("list")
        while self.current_token()[0] != 'RPAREN':
            # Внутри массива могут быть числа, имена или вложенные массивы
            value = self.parse_value()
            ET.SubElement(list_elem, "item").text = value
            if self.current_token()[0] == 'COMMA':
                self.consume('COMMA')
        self.consume('RPAREN')
        return ET.tostring(list_elem, encoding='unicode')