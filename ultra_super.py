import sys
import sqlite3
import matplotlib.pyplot as plt
from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit,
                             QPushButton, QVBoxLayout, QHBoxLayout,
                             QMessageBox, QTableWidget, QTableWidgetItem,
                             QTabWidget, QTextEdit, QSplitter)
from PyQt6.QtCore import Qt
from PyQt6 import uic


class HistoricalHeightsApp(QWidget):
    def __init__(self):
        super().__init__()
        self.database_file = 'historical_heights.db'
        self.init_database()
        self.init_ui()

    def init_database(self):
        """Инициализация базы данных"""
        try:
            conn = sqlite3.connect(self.database_file)
            cursor = conn.cursor()

            # Создаем таблицу
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS HistoricalHeights (
                ID INTEGER PRIMARY KEY,
                Name TEXT NOT NULL,
                Height_cm INTEGER NOT NULL,
                BirthYear INTEGER,
                DeathYear INTEGER,
                Achievements TEXT
            )
            ''')

            # Данные для вставки
            historical_figures = [
                (1, 'Клеопатра VII', 152, -69, -30, 'Последняя царица Египта'),
                (2, 'Александр Македонский', 155, -356, -323, 'Создатель одной из крупнейших империй'),
                (3, 'Екатерина II Великая', 157, 1729, 1796, 'Российская императрица'),
                (4, 'Жанна д\'Арк', 158, 1412, 1431, 'Национальная героиня Франции'),
                (5, 'Сократ', 165, -470, -399, 'Древнегреческий философ'),
                (6, 'Вольфганг Амадей Моцарт', 165, 1756, 1791, 'Великий композитор'),
                (7, 'Чингисхан', 165, 1162, 1227, 'Основатель Монгольской империи'),
                (8, 'Пифагор Самосский', 168, -570, -490, 'Древнегреческий математик'),
                (9, 'Иван Грозный', 170, 1530, 1584, 'Первый царь всея Руси'),
                (10, 'Наполеон Бонапарт', 170, 1769, 1821, 'Французский полководец и император'),
                (11, 'Гай Юлий Цезарь', 170, -100, -44, 'Римский полководец и диктатор'),
                (12, 'Александр Пушкин', 172, 1799, 1837, 'Великий русский поэт'),
                (13, 'Михаил Ломоносов', 180, 1711, 1765, 'Русский ученый-энциклопедист'),
                (14, 'Леонардо да Винчи', 180, 1452, 1519, 'Гений эпохи Возрождения'),
                (15, 'Петр I Великий', 204, 1672, 1725, 'Российский император-реформатор'),
                (16, 'Нефертити', 158, -1370, -1330, 'Царица Древнего Египта'),
                (17, 'Конфуций', 168, -551, -479, 'Китайский философ'),
                (18, 'Вильгельм Завоеватель', 173, 1028, 1087, 'Нормандский герцог, король Англии'),
                (19, 'Карл Великий', 184, 742, 814, 'Король франков, император'),
                (20, 'Спартак', 178, -111, -71, 'Вождь восстания рабов'),
                (21, 'Аристотель', 167, -384, -322, 'Древнегреческий философ'),
                (22, 'Христофор Колумб', 175, 1451, 1506, 'Мореплаватель'),
                (23, 'Микеланджело Буонарроти', 168, 1475, 1564, 'Великий скульптор и художник'),
                (24, 'Галилео Галилей', 169, 1564, 1642, 'Астроном и физик'),
                (25, 'Исаак Ньютон', 172, 1643, 1727, 'Физик и математик'),
                (26, 'Вольтер', 160, 1694, 1778, 'Французский философ'),
                (27, 'Фридрих Великий', 165, 1712, 1786, 'Король Пруссии'),
                (28, 'Елизавета I Тюдор', 178, 1533, 1603, 'Королева Англии'),
                (29, 'Мария-Антуанетта', 162, 1755, 1793, 'Королева Франции'),
                (30, 'Людовик XIV', 163, 1638, 1715, 'Король Франции, "Король-Солнце"')
            ]

            # Вставляем данные
            cursor.executemany('''
            INSERT OR REPLACE INTO HistoricalHeights 
            (ID, Name, Height_cm, BirthYear, DeathYear, Achievements) 
            VALUES (?, ?, ?, ?, ?, ?)
            ''', historical_figures)

            conn.commit()
            conn.close()
            print("База данных успешно инициализирована")

        except Exception as e:
            print(f"Ошибка при создании базы данных: {e}")

    def init_ui(self):
        """Инициализация графического интерфейса"""
        self.setWindowTitle("Историческая база данных - Мастер-класс для детей")
        self.setGeometry(100, 100, 900, 700)

        # Создаем вкладки
        tabs = QTabWidget()

        # Вкладка 1: Калькулятор роста
        calculator_tab = QWidget()
        self.setup_calculator_ui(calculator_tab)

        # Вкладка 2: Просмотр базы данных
        database_tab = QWidget()
        self.setup_database_ui(database_tab)

        # Вкладка 3: Статистика
        stats_tab = QWidget()
        self.setup_stats_ui(stats_tab)

        tabs.addTab(calculator_tab, "Калькулятор роста")
        tabs.addTab(database_tab, "База данных")
        tabs.addTab(stats_tab, "Статистика")

        layout = QVBoxLayout()
        layout.addWidget(tabs)
        self.setLayout(layout)

    def setup_calculator_ui(self, tab):
        """Настройка интерфейса калькулятора"""
        layout = QVBoxLayout()

        # Заголовок
        title = QLabel("Калькулятор идеального роста")
        title.setStyleSheet("font-size: 18pt; font-weight: bold; margin: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Поля ввода
        self.age_label = QLabel("Ваш возраст:")
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Введите ваш возраст")

        self.height_label = QLabel("Ваш текущий рост (см):")
        self.height_input = QLineEdit()
        self.height_input.setPlaceholderText("Введите ваш рост в см")

        # Кнопка расчета
        self.calculate_btn = QPushButton("Рассчитать идеальный рост!")
        self.calculate_btn.clicked.connect(self.calculate_growth)

        # Результат
        self.result_label = QLabel("Идеальный рост: ")
        self.result_label.setStyleSheet("font-size: 14pt; color: blue; margin: 10px;")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Информация о формуле
        info_label = QLabel("Формула: (рост × возраст) / 100 + 10 (шуточная формула для демонстрации)")
        info_label.setStyleSheet("font-size: 10pt; color: gray; margin: 5px;")
        info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Добавляем элементы
        layout.addWidget(self.age_label)
        layout.addWidget(self.age_input)
        layout.addWidget(self.height_label)
        layout.addWidget(self.height_input)
        layout.addWidget(self.calculate_btn)
        layout.addWidget(self.result_label)
        layout.addWidget(info_label)
        layout.addStretch()

        tab.setLayout(layout)

    def setup_database_ui(self, tab):
        """Настройка интерфейса базы данных"""
        layout = QVBoxLayout()

        # Заголовок
        title = QLabel("Исторические личности и их рост")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; margin: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Таблица для отображения данных
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Имя", "Рост (см)", "Достижения"])
        self.table.setSortingEnabled(True)

        # Загружаем данные в таблицу
        self.load_data_to_table()

        layout.addWidget(self.table)
        tab.setLayout(layout)

    def setup_stats_ui(self, tab):
        """Настройка интерфейса статистики"""
        layout = QVBoxLayout()

        title = QLabel("Статистика по историческим личностям")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; margin: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Текстовое поле для статистики
        self.stats_text = QTextEdit()
        self.stats_text.setReadOnly(True)

        # Кнопка для обновления статистики
        stats_btn = QPushButton("Обновить статистику")
        stats_btn.clicked.connect(self.show_statistics)

        # Кнопка для создания графика
        graph_btn = QPushButton("Создать график роста")
        graph_btn.clicked.connect(self.create_height_chart)

        layout.addWidget(stats_btn)
        layout.addWidget(graph_btn)
        layout.addWidget(self.stats_text)

        tab.setLayout(layout)

        # Показываем статистику при загрузке
        self.show_statistics()

    def load_data_to_table(self):
        """Загрузка данных из базы в таблицу"""
        try:
            conn = sqlite3.connect(self.database_file)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM HistoricalHeights")
            data = cursor.fetchall()
            conn.close()

            self.table.setRowCount(len(data))

            for row_idx, row_data in enumerate(data):
                for col_idx, cell_data in enumerate(row_data):
                    if col_idx == 5:  # Пропускаем столбец с годами для упрощения
                        continue
                    if col_idx > 4:  # Ограничиваем количество столбцов
                        break
                    item = QTableWidgetItem(str(cell_data))
                    self.table.setItem(row_idx, col_idx if col_idx < 4 else col_idx - 1, item)

            # Настраиваем размеры столбцов
            self.table.resizeColumnsToContents()

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные: {e}")

    def calculate_growth(self):
        """Расчет идеального роста"""
        try:
            if not self.age_input.text() or not self.height_input.text():
                QMessageBox.warning(self, "Внимание", "Пожалуйста, заполните все поля!")
                return

            age = int(self.age_input.text())
            height = int(self.height_input.text())

            # Шуточная формула для демонстрации
            if age <= 0 or height <= 0:
                QMessageBox.warning(self, "Ошибка", "Возраст и рост должны быть положительными числами!")
                return

            ideal = (height * age) / 100 + 10

            # Сравнение с историческими личностями
            conn = sqlite3.connect(self.database_file)
            cursor = conn.cursor()
            cursor.execute("SELECT Name, Height_cm FROM HistoricalHeights ORDER BY ABS(Height_cm - ?) LIMIT 3",
                           (ideal,))
            similar = cursor.fetchall()
            conn.close()

            result_text = f"Идеальный рост: {ideal:.1f} см\n\n"
            result_text += "Ближайшие исторические личности:\n"

            for name, hist_height in similar:
                difference = ideal - hist_height
                result_text += f"{name}: {hist_height} см (разница: {difference:+.1f} см)\n"

            self.result_label.setText(result_text)

        except ValueError:
            QMessageBox.critical(self, "Ошибка", "Пожалуйста, введите корректные числа!")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Произошла ошибка: {e}")

    def show_statistics(self):
        """Показать статистику"""
        try:
            conn = sqlite3.connect(self.database_file)
            cursor = conn.cursor()

            # Основная статистика
            cursor.execute("SELECT COUNT(*) FROM HistoricalHeights")
            total = cursor.fetchone()[0]

            cursor.execute("SELECT AVG(Height_cm) FROM HistoricalHeights")
            avg_height = cursor.fetchone()[0]

            cursor.execute("SELECT MAX(Height_cm) FROM HistoricalHeights")
            max_height = cursor.fetchone()[0]
            cursor.execute("SELECT Name FROM HistoricalHeights WHERE Height_cm = ?", (max_height,))
            max_person = cursor.fetchone()[0]

            cursor.execute("SELECT MIN(Height_cm) FROM HistoricalHeights")
            min_height = cursor.fetchone()[0]
            cursor.execute("SELECT Name FROM HistoricalHeights WHERE Height_cm = ?", (min_height,))
            min_person = cursor.fetchone()[0]

            # Распределение по росту
            ranges = [
                ("До 160 см", "Height_cm < 160"),
                ("160-170 см", "Height_cm BETWEEN 160 AND 170"),
                ("170-180 см", "Height_cm BETWEEN 170 AND 180"),
                ("Выше 180 см", "Height_cm > 180")
            ]

            stats_text = f"""=== СТАТИСТИКА БАЗЫ ДАННЫХ ===

Общее количество записей: {total}
Средний рост: {avg_height:.1f} см

Самый высокий: {max_person} ({max_height} см)
Самый низкий: {min_person} ({min_height} см)

РАСПРЕДЕЛЕНИЕ ПО РОСТУ:
"""

            for range_name, condition in ranges:
                cursor.execute(f"SELECT COUNT(*) FROM HistoricalHeights WHERE {condition}")
                count = cursor.fetchone()[0]
                percentage = (count / total) * 100
                stats_text += f"{range_name}: {count} человек ({percentage:.1f}%)\n"

            conn.close()

            self.stats_text.setText(stats_text)

        except Exception as e:
            self.stats_text.setText(f"Ошибка при загрузке статистики: {e}")

    def create_height_chart(self):
        """Создание графика роста"""
        try:
            conn = sqlite3.connect(self.database_file)
            cursor = conn.cursor()
            cursor.execute("SELECT Name, Height_cm FROM HistoricalHeights ORDER BY Height_cm")
            data = cursor.fetchall()
            conn.close()

            names = [row[0] for row in data]
            heights = [row[1] for row in data]

            plt.figure(figsize=(12, 8))
            bars = plt.barh(names, heights, color='skyblue')
            plt.xlabel('Рост (см)')
            plt.title('Рост известных исторических личностей')
            plt.grid(axis='x', alpha=0.3)

            # Добавляем подписи значений
            for bar, height in zip(bars, heights):
                plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2,
                         f'{height} см', ha='left', va='center')

            plt.tight_layout()
            plt.savefig('historical_heights_chart.png', dpi=300, bbox_inches='tight')
            plt.show()

            QMessageBox.information(self, "Успех", "График сохранен как 'historical_heights_chart.png'")

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось создать график: {e}")


def main():
    app = QApplication(sys.argv)
    window = HistoricalHeightsApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()