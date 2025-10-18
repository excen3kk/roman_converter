import pytest
from roman_converter import NumberConverter
from validator import InputValidator
from history_manager import ConversionHistory


class TestIntegration:

    @pytest.fixture
    def components(self):
        return {
            'converter': NumberConverter(),
            'validator': InputValidator(),
            'history': ConversionHistory()
        }

    @pytest.mark.parametrize("input_str,expected,conv_type", [
        ("1994", "MCMXCIV", "dec→rom"),
        ("MCMXCIV", 1994, "rom→dec"),
        ("2023", "MMXXIII", "dec→rom"),
        ("XLII", 42, "rom→dec")
    ])
    def test_full_conversion_flow(self, components, input_str, expected,
                                  conv_type):
        """Тест полного цикла преобразования."""
        converter = components['converter']
        validator = components['validator']
        history = components['history']

        # Валидация
        validation = validator.validate_input(input_str)
        assert validation['is_valid'] is True

        # Преобразование
        if validation['number_type'] == 'decimal':
            result = converter.decimal_to_roman(int(input_str))
        else:
            result = converter.roman_to_decimal(input_str)

        assert result == expected

        # Сохранение в историю
        history.add_entry(input_str, str(result), conv_type)

        # Проверяем историю
        entries = history.get_recent_entries(1)
        assert len(entries) == 1
        assert entries[0]['original'] == input_str
