import json
import datetime
from typing import List, Dict


class ConversionHistory:
    """Класс для управления историей преобразований."""

    def __init__(self, max_entries: int = 50):
        self.history: List[Dict] = []
        self.max_entries = max_entries

    def add_entry(self, original: str, result: str, conversion_type: str):
        """Добавляет запись в историю."""
        entry = {
            'timestamp': datetime.datetime.now().isoformat(),
            'original': original,
            'result': result,
            'type': conversion_type
        }

        self.history.append(entry)

        # Ограничиваем размер истории
        if len(self.history) > self.max_entries:
            self.history = self.history[-self.max_entries:]

    def get_recent_entries(self, count: int = 10) -> List[Dict]:
        """Возвращает последние записи."""
        return self.history[-count:] if self.history else []

    def clear_history(self):
        """Очищает историю."""
        self.history.clear()

    def export_to_file(self, filename: str):
        """Экспортирует историю в JSON файл."""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def import_from_file(self, filename: str):
        """Импортирует историю из JSON файла."""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.history = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.history = []
