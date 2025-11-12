import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from roman_converter import NumberConverter
from validator import InputValidator
from history_manager import ConversionHistory


class GUIApplication:
    """Графический интерфейс для конвертера чисел."""

    def __init__(self):
        # Инициализация компонентов
        self.converter = NumberConverter()
        self.validator = InputValidator()
        self.history = ConversionHistory()

        # Создание главного окна
        self.root = tk.Tk()
        self.root.title("Конвертер римских чисел")
        self.root.geometry("600x500")

        # Создание виджетов
        self.create_widgets()
        self.setup_layout()
        self.bind_events()

    def create_widgets(self):
        """Создает все элементы интерфейса."""

        # Основные элементы
        self.input_label = ttk.Label(self.root, text="Введите число:")
        self.input_entry = ttk.Entry(self.root, width=30, font=('Arial', 12))

        self.convert_button = ttk.Button(self.root, text="Преобразовать")
        self.clear_button = ttk.Button(self.root, text="Очистить")

        self.result_label = ttk.Label(self.root, text="Результат:",
                                      font=('Arial', 10, 'bold'))
        self.result_text = tk.Text(self.root, height=3, width=50,
                                   font=('Arial', 10), state='disabled')

        self.history_button = ttk.Button(self.root, text="История")
        self.help_button = ttk.Button(self.root, text="Справка")

        # Строка состояния
        self.status_bar = ttk.Label(self.root, text="Готов к работе",
                                    relief=tk.SUNKEN)

    def setup_layout(self):
        """Настраивает расположение элементов."""

        # Сетка для расположения
        self.input_label.grid(row=0, column=0, padx=10, pady=10, sticky='w')
        self.input_entry.grid(row=0, column=1, padx=10, pady=10, sticky='ew')

        self.convert_button.grid(row=1, column=0, padx=10, pady=5)
        self.clear_button.grid(row=1, column=1, padx=10, pady=5)

        self.result_label.grid(row=2, column=0, padx=10, pady=5, sticky='w')
        self.result_text.grid(row=3, column=0, columnspan=2, padx=10, pady=5,
                              sticky='ew')

        self.history_button.grid(row=4, column=0, padx=10, pady=10)
        self.help_button.grid(row=4, column=1, padx=10, pady=10)

        self.status_bar.grid(row=5, column=0, columnspan=2, sticky='ew')

        # Настройка расширяемости колонок
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(3, weight=1)

    def bind_events(self):
        """Привязывает обработчики событий."""
        self.convert_button.config(command=self.on_convert_click)
        self.clear_button.config(command=self.on_clear_click)
        self.history_button.config(command=self.show_history)
        self.help_button.config(command=self.show_help)

        # Обработка нажатия Enter в поле ввода
        self.input_entry.bind('<Return>',
                              lambda event: self.on_convert_click())

    def on_convert_click(self):
        try:
            input_text = self.input_entry.get().strip()

            if not input_text:
                self.show_error("Введите число для преобразования")
                return

            # 1. ВАЛИДАЦИЯ через InputValidator
            validation_result = self.validator.validate_input(input_text)

            if not validation_result['is_valid']:
                self.show_error(validation_result['error_message'])
                return

            # 2. ПРЕОБРАЗОВАНИЕ через соответствующий метод
            if validation_result['number_type'] == 'decimal':
                number = int(input_text)
                result = self.converter.decimal_to_roman(number)
                display_text = f"{input_text} → {result}"
                conv_type = 'dec→rom'
            else:  # roman
                # Используем normalized_input который уже прошел валидацию
                result = self.converter.roman_to_decimal(validation_result[
                    'normalized_input'])
                display_text = f"{input_text} → {result}"
                conv_type = 'rom→dec'

            # 3. ВЫВОД РЕЗУЛЬТАТА
            self.display_result(display_text)

            # 4. СОХРАНЕНИЕ В ИСТОРИЮ
            self.history.add_entry(input_text, str(result), conv_type)

            # 5. ОБНОВЛЕНИЕ СТАТУСА
            self.status_bar.config(text=f"Успешно: {conv_type}")

        except Exception as e:
            self.show_error(f"Ошибка преобразования: {e}")

    def display_result(self, text: str):
        """Выводит результат в текстовое поле."""
        self.result_text.config(state='normal')
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, text)
        self.result_text.config(state='disabled')

    def on_clear_click(self):
        """Обработчик очистки."""
        self.input_entry.delete(0, tk.END)
        self.result_text.config(state='normal')
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state='disabled')
        self.status_bar.config(text="Поля очищены")

    def show_history(self):
        """Показывает историю преобразований."""
        history_window = tk.Toplevel(self.root)
        history_window.title("История преобразований")
        history_window.geometry("500x300")

        history_text = scrolledtext.ScrolledText(history_window, width=60,
                                                 height=15)
        history_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        entries = self.history.get_recent_entries(20)
        if not entries:
            history_text.insert(tk.END, "История пуста")
        else:
            for entry in reversed(entries):
                history_text.insert(tk.END, f'''{entry['timestamp'][11:19]} |
                                    {entry['type']} | {entry['original']}
                                    → {entry['result']}\n''')

        history_text.config(state='disabled')

    def show_help(self):
        """Показывает справку."""
        help_text = """
        КОНВЕРТЕР РИМСКИХ ЧИСЕЛ

        • Введите десятичное число (1-3999) для преобразования в римское
        • Введите римское число для преобразования в десятичное
        • Римские числа: I=1, V=5, X=10, L=50, C=100, D=500, M=1000

        Правила:
        - Числа от 1 до 3999
        - Повторение: I,X,C,M - до 3 раз
        - Не повторяются: V,L,D
        - Вычитание: IV=4, IX=9, XL=40, XC=90, CD=400, CM=900
        """
        messagebox.showinfo("Справка", help_text)

    def show_error(self, message: str):
        """Показывает сообщение об ошибке."""
        messagebox.showerror("Ошибка", message)
        self.status_bar.config(text=f"Ошибка: {message}")

    def run(self):
        """Запускает приложение."""
        self.root.mainloop()
