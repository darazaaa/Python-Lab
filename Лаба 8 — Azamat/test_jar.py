import pytest
from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    custom_jar = Jar(5)
    assert custom_jar.capacity == 5
    assert custom_jar.size == 0

    empty_jar = Jar(0)
    assert empty_jar.capacity == 0
    assert empty_jar.size == 0

    for invalid in [-1, -10, 1.5, "12", None, True, False]:
        with pytest.raises(ValueError):
            Jar(invalid)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"
    jar.withdraw(4)
    assert str(jar) == "🍪" * 8


def test_deposit():
    jar = Jar(10)
    jar.deposit(0)
    assert jar.size == 0
    jar.deposit(3)
    assert jar.size == 3
    jar.deposit(7)
    assert jar.size == 10

    with pytest.raises(ValueError):
        jar.deposit(1)
    assert jar.size == 10

    jar = Jar(5)
    for invalid in [-1, 6, 1.5, "2", None, True, False]:
        with pytest.raises(ValueError):
            jar.deposit(invalid)
    assert jar.size == 0


def test_withdraw():
    jar = Jar(10)
    jar.deposit(6)
    jar.withdraw(0)
    assert jar.size == 6
    jar.withdraw(2)
    assert jar.size == 4
    jar.withdraw(4)
    assert jar.size == 0

    with pytest.raises(ValueError):
        jar.withdraw(1)
    assert jar.size == 0

    jar.deposit(3)
    for invalid in [-1, 4, 1.5, "2", None, True, False]:
        with pytest.raises(ValueError):
            jar.withdraw(invalid)
    assert jar.size == 3
