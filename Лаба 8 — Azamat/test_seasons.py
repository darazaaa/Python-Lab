from datetime import date
import pytest
from seasons import parse_date, calculate_minutes, minutes_to_words


def test_parse_date_valid():
    assert parse_date("2000-01-01") == date(2000, 1, 1)
    assert parse_date("2020-02-29") == date(2020, 2, 29)
    assert parse_date("1999-12-31") == date(1999, 12, 31)


def test_parse_date_invalid_format():
    for invalid in [
        "January 1, 1999",
        "1999/01/01",
        "99-01-01",
        "1999-1-1",
        "2000-01-01 ",
        " 2000-01-01",
        "2000-01-01\n",
        "cat",
        "",
    ]:
        with pytest.raises(ValueError):
            parse_date(invalid)


def test_parse_date_nonexistent():
    for invalid in [
        "2023-02-29",
        "2023-13-01",
        "2023-00-10",
        "2023-04-31",
        "0000-01-01",
    ]:
        with pytest.raises(ValueError):
            parse_date(invalid)


def test_calculate_minutes():
    assert calculate_minutes(date(2022, 1, 1), date(2023, 1, 1)) == 525600
    assert calculate_minutes(date(2024, 1, 1), date(2025, 1, 1)) == 527040
    assert calculate_minutes(date(2021, 1, 1), date(2023, 1, 1)) == 1051200
    assert calculate_minutes(date(2023, 1, 1), date(2025, 1, 1)) == 1052640
    assert calculate_minutes(date(2025, 6, 15), date(2025, 6, 15)) == 0


def test_calculate_minutes_future_date():
    with pytest.raises(ValueError):
        calculate_minutes(date(2026, 1, 2), date(2026, 1, 1))


def test_minutes_to_words():
    assert (
        minutes_to_words(525600)
        == "Five hundred twenty-five thousand, six hundred minutes"
    )
    assert (
        minutes_to_words(527040)
        == "Five hundred twenty-seven thousand forty minutes"
    )
    assert (
        minutes_to_words(1051200)
        == "One million, fifty-one thousand, two hundred minutes"
    )
    assert (
        minutes_to_words(1052640)
        == "One million, fifty-two thousand, six hundred forty minutes"
    )
    assert minutes_to_words(0) == "Zero minutes"


def test_minutes_to_words_invalid():
    for invalid in [-1, True, False, "525600"]:
        with pytest.raises(ValueError):
            minutes_to_words(invalid)
