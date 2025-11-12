import pytest
from validator import InputValidator


class TestInputValidator:

    @pytest.fixture
    def validator(self):
        return InputValidator()

    @pytest.mark.parametrize("valid_input", ["1", "100", "3999", "42"])
    def test_validate_decimal_valid(self, validator, valid_input):
        """Тест валидных десятичных чисел."""
        result = validator.validate_input(valid_input)
        assert result['is_valid'] is True
        assert result['number_type'] == 'decimal'

    @pytest.mark.parametrize("invalid_input", ["0", "4000", "-1", "3.14",
                                               "abc", ""])
    def test_validate_decimal_invalid(self, validator, invalid_input):
        """Тест невалидных десятичных чисел."""
        result = validator.validate_input(invalid_input)
        assert result['is_valid'] is False

    @pytest.mark.parametrize("valid_input", ["I", "IV", "IX", "XLII",
                                             "MCMXCIV", "MMXXIII"])
    def test_validate_roman_valid(self, validator, valid_input):
        """Тест валидных римских чисел."""
        result = validator.validate_input(valid_input)
        assert result['is_valid'] is True
        assert result['number_type'] == 'roman'

    @pytest.mark.parametrize("invalid_input", [
        "IIII",  # Слишком много I
        "VV",    # V не повторяется
        "IL",    # Недопустимая комбинация
        "XM",    # Недопустимая комбинация
        "ABC",   # Не римские символы
        ""       # Пустая строка
    ])
    def test_validate_roman_invalid(self, validator, invalid_input):
        """Тест невалидных римских чисел."""
        result = validator.validate_input(invalid_input)
        assert result['is_valid'] is False

    @pytest.mark.parametrize("mixed_case", ["iv", "XlIi", "mcMxcIv"])
    def test_case_sensitivity(self, validator, mixed_case):
        """Тест чувствительности к регистру -
        должен отвергать смешанный регистр."""
        result = validator.validate_input(mixed_case)
        assert result['is_valid'] is False
        assert "регистр" in result['error_message'].lower()

    @pytest.mark.parametrize("invalid_combo", [
        "IVV",  # После IV не может быть V
        "IXX",  # После IX не может быть X
        "XLL",  # После XL не может быть L
        "XCC",  # После XC не может быть C
        "CDD",  # После CD не может быть D
        "CMM",  # После CM не может быть M
    ])
    def test_invalid_subtraction_combinations(self, validator, invalid_combo):
        """Тест невалидных комбинаций с вычитанием."""
        result = validator.validate_input(invalid_combo)
        assert result['is_valid'] is False
