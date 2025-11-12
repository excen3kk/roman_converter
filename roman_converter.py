class NumberConverter:
    """Конвертер чисел между десятичной и римской системами счисления."""

    def __init__(self):
        # Для decimal_to_roman - нужен убывающий порядок
        self.conversion_map = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]

        # Для roman_to_decimal - быстрый поиск по символам
        self.roman_values = {symbol: value for value, symbol in
                             self.conversion_map}

    def decimal_to_roman(self, number: int) -> str:
        """Преобразует десятичное число в римскую систему счисления."""

        # Добавляем проверку диапазона
        if not isinstance(number, int):
            raise TypeError(f'Ожидается целое число, получен {type(number)}')
        if number < 1 or number > 3999:
            raise ValueError(
                f'Число должно быть от 1 до 3999, получено {number}')

        # Остальная логика без изменений
        result = []
        remaining = number
        for value, numeral in self.conversion_map:
            while remaining >= value:
                result.append(numeral)
                remaining -= value
        return "".join(result)

    def roman_to_decimal(self, number: str) -> int:
        """Преобразует римское число в десятичную систему счисления."""
        # Проверяем что все символы в верхнем регистре
        if number != number.upper():
            raise ValueError("Римские числа должны быть в верхнем регистре")

        # Остальная логика
        total = 0
        prev_value = 0
        for n in number[::-1]:
            now = self.roman_values[n]
            if now < prev_value:
                total -= now
            else:
                total += now
            prev_value = now
        return total

    def auto_convert(self, input_str: str) -> dict:
        """Автоматически определяет тип и конвертирует."""
        try:
            if input_str.isdigit():
                # Проверяем что это действительно число
                number = int(input_str)
                if 1 <= number <= 3999:
                    return {
                        'type': 'decimal',
                        'result': self.decimal_to_roman(number)
                    }
                else:
                    raise ValueError(f"Число {number} вне диапазона 1-3999")
            else:
                # Для римских чисел
                upper_input = input_str.upper()
                return {
                    'type': 'roman',
                    'result': self.roman_to_decimal(upper_input)
                }
        except Exception as e:
            # Возвращаем ошибку в структурированном виде
            return {
                'type': 'error',
                'result': str(e)
            }
