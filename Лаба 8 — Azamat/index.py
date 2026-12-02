"""Личная версия лабораторной работы по вычислению возраста в минутах."""

from datetime import date


def calculate_minutes(birth_date, today=None):
    today = today or date.today()
    if birth_date > today:
        raise ValueError("Дата рождения не может быть в будущем")

    difference = today - birth_date
    return difference.days * 24 * 60


def main():
    raw_date = input("Введите дату рождения (ГГГГ-ММ-ДД): ").strip()
    try:
        birth_date = date.fromisoformat(raw_date)
        minutes = calculate_minutes(birth_date)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return

    print(f"Возраст: {minutes} минут")


if __name__ == "__main__":
    main()
