import pytest
import tempfile
import os
from history_manager import ConversionHistory


class TestConversionHistory:

    @pytest.fixture
    def history(self):
        return ConversionHistory(max_entries=5)

    def test_add_entry(self, history):
        """Тест добавления записей в историю."""
        history.add_entry("10", "X", "dec→rom")
        history.add_entry("X", "10", "rom→dec")

        entries = history.get_recent_entries(2)
        assert len(entries) == 2
        assert entries[0]['original'] == "10"
        assert entries[1]['result'] == "10"

    def test_max_entries_limit(self, history):
        """Тест ограничения максимального количества записей."""
        for i in range(10):
            history.add_entry(str(i), str(i), "test")

        entries = history.get_recent_entries(10)
        assert len(entries) == 5  # Должно быть ограничено max_entries

    def test_clear_history(self, history):
        """Тест очистки истории."""
        history.add_entry("10", "X", "dec→rom")
        history.clear_history()

        entries = history.get_recent_entries()
        assert len(entries) == 0

    def test_export_import(self, history):
        """Тест экспорта и импорта истории."""
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', delete=False,
                                         suffix='.json') as f:
            temp_file = f.name

        try:
            # Добавляем данные и экспортируем
            history.add_entry("10", "X", "dec→rom")
            history.add_entry("X", "10", "rom→dec")
            history.export_to_file(temp_file)

            # Создаем новую историю и импортируем
            new_history = ConversionHistory()
            new_history.import_from_file(temp_file)

            entries = new_history.get_recent_entries(2)
            assert len(entries) == 2
            assert entries[0]['original'] == "10"
            assert entries[1]['original'] == "X"

        finally:
            # Удаляем временный файл
            if os.path.exists(temp_file):
                os.unlink(temp_file)
