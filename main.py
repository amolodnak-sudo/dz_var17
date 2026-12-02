import sys
from lexer import tokenize
from parser import Parser


def main():
    # Читаем весь текст из стандартного ввода
    input_text = sys.stdin.read()

    try:
        tokens = tokenize(input_text)
        parser = Parser(tokens)
        xml_output = parser.parse()
        # Выводим результат в стандартный вывод
        print(xml_output)
    except SyntaxError as e:
        # Выводим сообщение об ошибке в stderr
        print(f"Синтаксическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()