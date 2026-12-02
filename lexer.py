import re

# Определяем типы токенов
TOKEN_TYPES = [
    ('NUMBER', r'[+-]?(?:[1-9][0-9]*|0)'),  # Числа (включая отрицательные)
    ('NAME', r'[A-Za-z]+'),  # Имена (только латиница)
    ('ASSIGN', r'<-'),  # Оператор присваивания
    ('LBRACE', r'\{'),  # Начало вычисляемого выражения
    ('RBRACE', r'\}'),  # Конец вычисляемого выражения
    ('LPAREN', r'\('),  # Левая скобка (для массивов и функций)
    ('RPAREN', r'\)'),  # Правая скобка
    ('PLUS', r'\+'),  # Плюс
    ('MINUS', r'-'),  # Минус
    ('COMMA', r','),  # Запятая
    ('KEYWORD', r'\b(?:list|max|mod)\b'),  # Ключевые слова
    ('SKIP', r'[ \t\n]+'),  # Пробелы и переводы строк
    ('MISMATCH', r'.'),  # Любой другой символ (ошибка)
]


def tokenize(text):
    """
    Преобразует текст в список токенов.
    Предварительно удаляет многострочные комментарии.
    """
    # Удаляем многострочные комментарии /* ... */
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)

    tokens = []
    pos = 0
    while pos < len(text):
        match = None
        for token_type, pattern in TOKEN_TYPES:
            regex = re.compile(pattern)
            match = regex.match(text, pos)
            if match:
                value = match.group(0)
                if token_type != 'SKIP':
                    tokens.append((token_type, value))
                pos = match.end()
                break
        if not match:
            # Если не удалось распознать символ, это синтаксическая ошибка
            raise SyntaxError(f"Неизвестный символ: '{text[pos]}' в позиции {pos}")

    tokens.append(('EOF', ''))  # Конец файла
    return tokens