class InputValidator:
    """Класс для валидации входных данных римских и десятичных чисел."""

    def __init__(self):
        # Допустимые римские символы
        self.roman_symbols = {'M', 'D', 'C', 'L', 'X', 'V', 'I'}

        # Допустимые комбинации вычитания
        self.allowed_subtractions = {
            'I': {'V', 'X'},    # IV, IX
            'X': {'L', 'C'},    # XL, XC
            'C': {'D', 'M'}     # CD, CM
        }

        # Неповторяемые символы
        self.non_repeatable = {'V', 'L', 'D'}

        # Символы с ограничением повторов (макс 3)
        self.limited_repeats = {'I', 'X', 'C', 'M'}

    def validate_input(self, input_str: str) -> dict:
        """
        Основной метод валидации входных данных.

        Returns:
            dict: {
                'is_valid': bool,
                'error_message': str,
                'number_type': 'decimal'|'roman'|'unknown',
                'normalized_input': str
            }
        """
        # Нормализация ввода
        normalized = input_str.strip()

        if not normalized:
            return {
                'is_valid': False,
                'error_message': 'Введите число',
                'number_type': 'unknown',
                'normalized_input': normalized
            }

        # Проверяем, является ли числом
        if normalized.isdigit():
            return self._validate_decimal(normalized)
        else:
            return self._validate_roman(normalized)

    def _validate_decimal(self, text: str) -> dict:
        """Проверяет валидность десятичного числа."""
        try:
            number = int(text)
            if 1 <= number <= 3999:
                return {
                    'is_valid': True,
                    'error_message': '',
                    'number_type': 'decimal',
                    'normalized_input': text
                }
            else:
                return {
                    'is_valid': False,
                    'error_message':
                        f'Число должно быть от 1 до 3999 (получено {number})',
                    'number_type': 'decimal',
                    'normalized_input': text
                }
        except ValueError:
            return {
                'is_valid': False,
                'error_message': 'Некорректное десятичное число',
                'number_type': 'unknown',
                'normalized_input': text
            }

    def _validate_roman(self, text: str) -> dict:
        """Проверяет валидность римского числа."""
        # ЖЕСТКАЯ проверка регистра - не нормализуем, а отвергаем
        if text != text.upper():
            return {
                'is_valid': False,
                'error_message':
                    'Римские числа должны быть в ВЕРХНЕМ регистре',
                'number_type': 'roman',
                'normalized_input': text  # не нормализуем!
            }

        # Проверка символов
        for char in text:
            if char not in self.roman_symbols:
                return {
                    'is_valid': False,
                    'error_message': f'Недопустимый символ: {char}',
                    'number_type': 'roman',
                    'normalized_input': text
                }

        # Проверка правил
        error_msg = self._check_roman_rules(text)
        if error_msg:
            return {
                'is_valid': False,
                'error_message': error_msg,
                'number_type': 'roman',
                'normalized_input': text
            }

        return {
            'is_valid': True,
            'error_message': '',
            'number_type': 'roman',
            'normalized_input': text
        }

    def _check_roman_rules(self, roman: str) -> str:
        """
        Проверяет правила написания римских чисел.
        Возвращает сообщение об ошибке или пустую строку если всё ок.
        """
        if not roman:
            return "Пустая строка"

        prev_char = None
        repeat_count = 1

        for i, current_char in enumerate(roman):
            # Проверка повторов
            if current_char == prev_char:
                repeat_count += 1
                if current_char in self.non_repeatable:
                    return f"Символ '{current_char}' не может повторяться"
                if (current_char in self.limited_repeats and repeat_count > 3):
                    return f"Символ '{current_char}' повторяется более 3 раз"
            else:
                repeat_count = 1

            # Проверка комбинаций вычитания
            if i < len(roman) - 1:
                next_char = roman[i + 1]

                # Если текущий символ меньше следующего - это вычитание
                if (
                    self._get_roman_value(
                        current_char
                        ) < self._get_roman_value(next_char)):

                    # Проверяем допустимость комбинации
                    if (current_char not in self.allowed_subtractions or
                        next_char not in self.allowed_subtractions[
                            current_char]):
                        return f"Недопустимая комбинация: {current_char}{
                            next_char}"

                    # Проверка что перед вычитанием только один символ
                    if i > 0:
                        prev_prev_char = roman[i - 1]
                        if (self._get_roman_value(
                            prev_prev_char
                            ) <= self._get_roman_value(
                                current_char)):
                            return f"Некорректная запись: '{roman[i-1]}{
                                current_char}{next_char}'"

                    # Проверка что после вычитания не идет тот же символ
                    if i < len(roman) - 2:  # Если есть символ после next_char
                        next_next_char = roman[i + 2]
                        if next_next_char == next_char:
                            return f"Некорректная запись: '{current_char}{
                                next_char}{next_next_char}'"

            prev_char = current_char

        return ""

    def _get_roman_value(self, char: str) -> int:
        """Возвращает числовое значение римского символа."""
        values = {
            'M': 1000, 'D': 500, 'C': 100,
            'L': 50, 'X': 10, 'V': 5, 'I': 1
        }
        return values.get(char, 0)
