import sys
import sqlite3  # НОВОЕ: Импорт для работы с БД
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton


class GrowthCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.mode = "normal"

        # НОВОЕ: Путь к базе данных
        self.db_path = "resources/historical_heights.db"

        self.setWindowTitle("Калькулятор роста")
        self.setGeometry(300, 300, 300, 200)

        layout = QVBoxLayout()

        self.input_label = QLabel("Введите рост (см):")
        self.input_field = QLineEdit()
        self.calculate_btn = QPushButton("Показать рост")
        self.mode_btn = QPushButton("Перейти в идеальный режим")
        self.mode_btn.clicked.connect(self.toggle_mode)
        self.result_label = QLabel("Результат появится здесь")

        self.calculate_btn.clicked.connect(self.calculate)

        layout.addWidget(self.input_label)
        layout.addWidget(self.input_field)
        layout.addWidget(self.calculate_btn)
        layout.addWidget(self.mode_btn)
        layout.addWidget(self.result_label)

        self.setLayout(layout)
        self.show()

    def toggle_mode(self):
        if self.mode == "normal":
            self.mode = "ideal"
            self.mode_btn.setText("Перейти в обычный режим")
            self.input_label.setText("Введите возраст:")
            self.calculate_btn.setText("Рассчитать идеальный рост")
        else:
            self.mode = "normal"
            self.mode_btn.setText("Перейти в идеальный режим")
            self.input_label.setText("Введите рост (см):")
            self.calculate_btn.setText("Показать рост")

    # НОВОЕ: Метод для работы с базой данных
    def get_similar_figures(self, height):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT Name, Height_cm FROM HistoricalHeights ORDER BY ABS(Height_cm - ?) LIMIT 3", (height,))
        similar = cursor.fetchall()
        conn.close()

        result = "\nБлижайшие исторические личности:\n"
        for name, hist_height in similar:
            result += f"• {name}: {hist_height} см\n"
        return result

    def calculate(self):
        value = int(self.input_field.text())

        if self.mode == "normal":
            # НОВОЕ: Добавляем сравнение с историческими личностями
            result = f"Ваш рост: {value} см"
            result += self.get_similar_figures(value)
            self.result_label.setText(result)
        else:
            ideal_height = value * 5 + 100
            # НОВОЕ: Добавляем сравнение с историческими личностями
            result = f"Идеальный рост: {ideal_height} см"
            result += self.get_similar_figures(ideal_height)
            self.result_label.setText(result)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GrowthCalculator()
    sys.exit(app.exec())
