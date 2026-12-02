def evaluate_expression(expr, context):
    """
    Вычисляет выражение, используя словарь context для поиска значений имен.
    Поддерживает: +, -, max(), mod().
    """
    # Простая реализация для инфиксных выражений
    # Для полноценной работы рекомендуется использовать shunting-yard алгоритм
    # или встроенный eval с безопасным окружением.
    try:
        # Безопасное окружение для eval
        safe_env = {**context, 'max': max, 'mod': lambda a, b: a % b}
        # Заменяем ^{...} на просто выражение для eval
        result = eval(expr, {"__builtins__": {}}, safe_env)
        return str(result)
    except Exception as e:
        raise ValueError(f"Ошибка вычисления выражения '{expr}': {e}")