"""Лабораторная работа 8: возраст в минутах словами.

Авторская версия Азамата: расчёт, разбор даты и форматирование результата
разделены на небольшие функции, чтобы их можно было отдельно тестировать.
"""

from datetime import date
import re
import sys
import inflect


def main():
    try:
        birth_date = parse_date(input("Date of birth (YYYY-MM-DD): "))
        minutes = calculate_minutes(birth_date, date.today())
    except ValueError:
        sys.exit("Invalid date. Use the YYYY-MM-DD format.")
    print(minutes_to_words(minutes))


def parse_date(date_str):
    if not isinstance(date_str, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_str):
        raise ValueError("Invalid date")
    year, month, day = map(int, date_str.split("-"))
    return date(year, month, day)


def calculate_minutes(birth_date, today=None):
    if today is None:
        today = date.today()
    if birth_date > today:
        raise ValueError("Invalid date")
    delta = today - birth_date
    return delta.days * 24 * 60


def minutes_to_words(minutes):
    if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0:
        raise ValueError("Invalid minutes")
    p = inflect.engine()
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
