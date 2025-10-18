import pytest
from roman_converter import NumberConverter


class TestNumberConverter:

    @pytest.fixture
    def converter(self):
        return NumberConverter()

    # Параметризованные тесты для decimal_to_roman
    @pytest.mark.parametrize("decimal,expected", [
        (1, "I"), (4, "IV"), (5, "V"), (9, "IX"),
        (10, "X"), (40, "XL"), (50, "L"), (90, "XC"),
        (100, "C"), (400, "CD"), (500, "D"), (900, "CM"),
        (1000, "M")
    ])
    def test_decimal_to_roman_basic(self, converter, decimal, expected):
        """Тест базовых преобразований."""
        assert converter.decimal_to_roman(decimal) == expected

    @pytest.mark.parametrize("decimal,expected", [
        (1994, "MCMXCIV"), (2023, "MMXXIII"), (3999, "MMMCMXCIX"),
        (444, "CDXLIV"), (888, "DCCCLXXXVIII"), (1492, "MCDXCII")
    ])
    def test_decimal_to_roman_complex(self, converter, decimal, expected):
        """Тест сложных чисел."""
        assert converter.decimal_to_roman(decimal) == expected

    @pytest.mark.parametrize("invalid_input", [0, 4000, -1])
    def test_decimal_to_roman_invalid_range(self, converter, invalid_input):
        """Тест невалидного диапазона."""
        with pytest.raises(ValueError):
            converter.decimal_to_roman(invalid_input)

    def test_decimal_to_roman_invalid_type(self, converter):
        """Тест невалидного типа."""
        with pytest.raises(TypeError):
            converter.decimal_to_roman("123")

    # Тесты roman_to_decimal
    @pytest.mark.parametrize("roman,expected", [
        ("I", 1), ("IV", 4), ("V", 5), ("IX", 9),
        ("X", 10), ("XL", 40), ("L", 50), ("XC", 90),
        ("C", 100), ("CD", 400), ("D", 500), ("CM", 900),
        ("M", 1000)
    ])
    def test_roman_to_decimal_basic(self, converter, roman, expected):
        """Тест базовых римских чисел."""
        assert converter.roman_to_decimal(roman) == expected

    @pytest.mark.parametrize("roman,expected", [
        ("MCMXCIV", 1994), ("MMXXIII", 2023), ("MMMCMXCIX", 3999),
        ("CDXLIV", 444), ("DCCCLXXXVIII", 888), ("MCDXCII", 1492)
    ])
    def test_roman_to_decimal_complex(self, converter, roman, expected):
        """Тест сложных римских чисел."""
        assert converter.roman_to_decimal(roman) == expected

    @pytest.mark.parametrize("input_str,expected", [
        ("1994", "MCMXCIV"), ("2023", "MMXXIII"),
        ("MCMXCIV", 1994), ("MMXXIII", 2023)
    ])
    def test_auto_convert(self, converter, input_str, expected):
        """Тест автоматического определения типа."""
        result = converter.auto_convert(input_str)
        assert result['result'] == expected
