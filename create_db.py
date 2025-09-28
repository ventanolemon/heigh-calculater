import sqlite3


def create_historical_database():
    # Создаем подключение к базе данных (файл создастся автоматически)
    conn = sqlite3.connect('resources/historical_heights.db')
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

    # Данные для вставки (30 исторических личностей)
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
        (22, 'Христофор Колумб', 175, 1451, 1506, 'Моpeплаватель'),
        (23, 'Микеланджело Буонарроти', 168, 1475, 1564, 'Великий скульптор и художник'),
        (24, 'Галилео Галилей', 169, 1564, 1642, 'Астроном и физик'),
        (25, 'Исаак Ньютон', 172, 1643, 1727, 'Физик и математик'),
        (26, 'Вольтер', 160, 1694, 1778, 'Французский философ'),
        (27, 'Фридрих Великий', 165, 1712, 1786, 'Король Пруссии'),
        (28, 'Елизавета I Тюдор', 178, 1533, 1603, 'Королева Англии'),
        (29, 'Мария-Антуанетта', 162, 1755, 1793, 'Королева Франции'),
        (30, 'Людовик XIV', 163, 1638, 1715, 'Король Франции, "Король-Солнце"')
    ]

    # Вставляем данные в таблицу
    cursor.executemany('''
    INSERT OR REPLACE INTO HistoricalHeights 
    (ID, Name, Height_cm, BirthYear, DeathYear, Achievements) 
    VALUES (?, ?, ?, ?, ?, ?)
    ''', historical_figures)

    # Сохраняем изменения
    conn.commit()

    # Проверяем, что данные добавились
    cursor.execute("SELECT COUNT(*) FROM HistoricalHeights")
    count = cursor.fetchone()[0]
    print(f"База данных создана успешно! Добавлено записей: {count}")

    # Показываем несколько записей для проверки
    print("\nПервые 5 записей в базе:")
    cursor.execute("SELECT * FROM HistoricalHeights LIMIT 5")
    for row in cursor.fetchall():
        print(row)

    # Закрываем соединение
    conn.close()


# Дополнительная функция для работы с базой данных
def query_database():
    """Функция для выполнения запросов к базе данных"""
    conn = sqlite3.connect('resources/historical_heights.db')
    cursor = conn.cursor()

    # Примеры запросов для мастер-класса
    print("\n=== Примеры запросов для мастер-класса ===")

    # 1. Самый высокий и самый низкий
    cursor.execute("SELECT Name, Height_cm FROM HistoricalHeights ORDER BY Height_cm DESC LIMIT 1")
    tallest = cursor.fetchone()
    cursor.execute("SELECT Name, Height_cm FROM HistoricalHeights ORDER BY Height_cm ASC LIMIT 1")
    shortest = cursor.fetchone()
    print(f"Самый высокий: {tallest[0]} ({tallest[1]} см)")
    print(f"Самый низкий: {shortest[0]} ({shortest[1]} см)")

    # 2. Средний рост
    cursor.execute("SELECT AVG(Height_cm) FROM HistoricalHeights")
    avg_height = cursor.fetchone()[0]
    print(f"Средний рост: {avg_height:.1f} см")

    # 3. Количество людей по диапазонам роста
    print("\nРаспределение по росту:")
    ranges = [
        ("До 160 см", "Height_cm < 160"),
        ("160-170 см", "Height_cm BETWEEN 160 AND 170"),
        ("170-180 см", "Height_cm BETWEEN 170 AND 180"),
        ("Выше 180 см", "Height_cm > 180")
    ]

    for range_name, condition in ranges:
        cursor.execute(f"SELECT COUNT(*) FROM HistoricalHeights WHERE {condition}")
        count = cursor.fetchone()[0]
        print(f"{range_name}: {count} человек")

    conn.close()


if __name__ == "__main__":
    create_historical_database()
    query_database()
