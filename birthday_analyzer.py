#!/usr/bin/env python3
"""
Кейс-задача №2: Стилистическое преобразование чисел.

Программа работает с датой рождения пользователя:
- определяет день недели
- проверяет високосность года
- вычисляет возраст
- отображает дату в виде ASCII-графики
"""

from datetime import date, datetime


# Шаблоны цифр для отображения на "электронном табло"
# Каждая цифра представлена списком из 5 строк (высота символа)
DIGIT_PATTERNS = {
    '0': [
        " *** ",
        "*   *",
        "*   *",
        "*   *",
        " *** "
    ],
    '1': [
        "  *  ",
        " **  ",
        "  *  ",
        "  *  ",
        " *** "
    ],
    '2': [
        " *** ",
        "*   *",
        "  ** ",
        " *   ",
        "*****"
    ],
    '3': [
        " *** ",
        "*   *",
        "  ** ",
        "*   *",
        " *** "
    ],
    '4': [
        "*   *",
        "*   *",
        "*****",
        "    *",
        "    *"
    ],
    '5': [
        "*****",
        "*    ",
        "**** ",
        "    *",
        "**** "
    ],
    '6': [
        " *** ",
        "*    ",
        "**** ",
        "*   *",
        " *** "
    ],
    '7': [
        "*****",
        "    *",
        "   * ",
        "  *  ",
        "  *  "
    ],
    '8': [
        " *** ",
        "*   *",
        " *** ",
        "*   *",
        " *** "
    ],
    '9': [
        " *** ",
        "*   *",
        " ****",
        "    *",
        " *** "
    ],
    ' ': [
        "     ",
        "     ",
        "     ",
        "     ",
        "     "
    ]
}

# Названия дней недели на русском языке
WEEKDAYS_RU = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье"
]


def get_weekday(day: int, month: int, year: int) -> str:
    """
    Определяет день недели для заданной даты.

    Args:
        day: День месяца (1-31)
        month: Месяц (1-12)
        year: Год (например, 1990)

    Returns:
        Название дня недели на русском языке
    """
    # Создаём объект даты и получаем номер дня недели (0 = понедельник)
    birth_date = date(year, month, day)
    weekday_index = birth_date.weekday()

    return WEEKDAYS_RU[weekday_index]


def is_leap_year(year: int) -> bool:
    """
    Проверяет, является ли год високосным.

    Год является високосным, если:
    - делится на 4, но не делится на 100
    - ИЛИ делится на 400

    Args:
        year: Проверяемый год

    Returns:
        True если год високосный, False в противном случае
    """
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def calculate_age(day: int, month: int, year: int) -> int:
    """
    Вычисляет текущий возраст пользователя.

    Учитывает, был ли уже день рождения в текущем году.

    Args:
        day: День рождения
        month: Месяц рождения
        year: Год рождения

    Returns:
        Полный возраст в годах
    """
    today = date.today()
    birth_date = date(year, month, day)

    # Базовый расчёт разницы в годах
    age = today.year - birth_date.year

    # Корректировка: если день рождения ещё не наступил в этом году
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


def render_date_as_ascii(day: int, month: int, year: int) -> str:
    """
    Формирует строковое представление даты в виде ASCII-графики.

    Дата отображается в формате "ДД ММ ГГГГ", где каждая цифра
    прорисована звёздочками в стиле электронного табло.

    Args:
        day: День
        month: Месяц
        year: Год

    Returns:
        Многострочная строка с ASCII-представлением даты
    """
    # Форматируем дату: день и месяц с ведущими нулями
    date_string = f"{day:02d} {month:02d} {year}"

    # Собираем результат построчно (5 строк высотой)
    result_lines = []

    for row in range(5):
        line_parts = []

        for char in date_string:
            # Получаем соответствующую строку шаблона для символа
            pattern = DIGIT_PATTERNS.get(char, DIGIT_PATTERNS[' '])
            line_parts.append(pattern[row])

        # Соединяем части строки с небольшим отступом
        result_lines.append("  ".join(line_parts))

    return "\n".join(result_lines)


def get_validated_input(prompt: str, min_val: int, max_val: int) -> int:
    """
    Запрашивает у пользователя целое число с валидацией диапазона.

    Args:
        prompt: Текст приглашения для ввода
        min_val: Минимально допустимое значение
        max_val: Максимально допустимое значение

    Returns:
        Валидное целое число в заданном диапазоне
    """
    while True:
        try:
            value = int(input(prompt))

            if min_val <= value <= max_val:
                return value
            else:
                print(f"Ошибка: введите число от {min_val} до {max_val}")

        except ValueError:
            print("Ошибка: введите корректное целое число")


def get_birth_date() -> tuple[int, int, int]:
    """
    Запрашивает у пользователя дату рождения.

    Returns:
        Кортеж (день, месяц, год)
    """
    print("=" * 50)
    print("Введите дату вашего рождения")
    print("=" * 50)

    current_year = datetime.now().year

    # Запрашиваем компоненты даты с валидацией
    day = get_validated_input("День (1-31): ", 1, 31)
    month = get_validated_input("Месяц (1-12): ", 1, 12)
    year = get_validated_input(
        f"Год ({current_year - 120}-{current_year}): ",
        current_year - 120,
        current_year
    )

    # Дополнительная проверка корректности даты
    try:
        date(year, month, day)
    except ValueError:
        print("Ошибка: такой даты не существует!")
        return get_birth_date()

    return day, month, year


def main():
    """
    Главная функция программы.

    Координирует ввод данных, вычисления и вывод результатов.
    """
    # Получаем дату рождения от пользователя
    day, month, year = get_birth_date()

    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ АНАЛИЗА")
    print("=" * 50)

    # Определяем день недели
    weekday = get_weekday(day, month, year)
    print(f"\nДень недели рождения: {weekday}")

    # Проверяем високосность года
    leap_status = "ДА" if is_leap_year(year) else "НЕТ"
    print(f"Високосный год: {leap_status}")

    # Вычисляем возраст
    age = calculate_age(day, month, year)
    print(f"Текущий возраст: {age} лет")

    # Выводим дату в виде ASCII-графики
    print("\n" + "=" * 50)
    print("ДАТА РОЖДЕНИЯ НА ЭЛЕКТРОННОМ ТАБЛО")
    print("=" * 50 + "\n")

    ascii_date = render_date_as_ascii(day, month, year)
    print(ascii_date)

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()