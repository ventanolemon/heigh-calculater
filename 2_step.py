import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton


class GrowthCalculator(QWidget):
    def __init__(self):
        super().__init__()
        # НОВОЕ: Добавляем переменную режима
        self.mode = "normal"

        self.setWindowTitle("Калькулятор роста")
        self.setGeometry(300, 300, 300, 200)

        layout = QVBoxLayout()

        self.input_label = QLabel("Введите рост (см):")
        self.input_field = QLineEdit()
        self.calculate_btn = QPushButton("Показать рост")

        # НОВОЕ: Кнопка переключения режимов
        self.mode_btn = QPushButton("Перейти в идеальный режим")
        self.mode_btn.clicked.connect(self.toggle_mode)

        self.result_label = QLabel("Результат появится здесь")

        self.calculate_btn.clicked.connect(self.calculate)

        layout.addWidget(self.input_label)
        layout.addWidget(self.input_field)
        layout.addWidget(self.calculate_btn)
        # НОВОЕ: Добавляем кнопку режима
        layout.addWidget(self.mode_btn)
        layout.addWidget(self.result_label)

        self.setLayout(layout)
        self.show()

    # НОВОЕ: Метод переключения режимов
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

    def calculate(self):
        value = self.input_field.text()

        # НОВОЕ: Разная логика для разных режимов
        if self.mode == "normal":
            self.result_label.setText(f"Ваш рост: {value} см")
        else:
            # НОВОЕ: Формула для идеального роста
            ideal_height = int(value) * 5 + 100
            self.result_label.setText(f"Идеальный рост: {ideal_height} см")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GrowthCalculator()
    sys.exit(app.exec())