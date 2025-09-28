import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton


class GrowthCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор роста")
        self.setGeometry(300, 300, 300, 200)

        layout = QVBoxLayout()

        # НОВОЕ: Поле ввода и кнопка для обычного режима
        self.input_label = QLabel("Введите рост (см):")
        self.input_field = QLineEdit()
        self.calculate_btn = QPushButton("Показать рост")
        self.result_label = QLabel("Результат появится здесь")

        # НОВОЕ: Подключаем кнопку
        self.calculate_btn.clicked.connect(self.calculate)

        # НОВОЕ: добавляем в layout (можно раздать)
        layout.addWidget(self.input_label)
        layout.addWidget(self.input_field)
        layout.addWidget(self.calculate_btn)
        layout.addWidget(self.result_label)

        self.setLayout(layout)
        self.show()

    # НОВОЕ: Метод расчета
    def calculate(self):
        value = self.input_field.text()
        self.result_label.setText(f"Ваш рост: {value} см")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GrowthCalculator()
    sys.exit(app.exec())