"""Моя реализация банки печенья с проверкой допустимых операций."""


class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")

        self.capacity = capacity
        self.size = 0

    def __str__(self):
        return "🍪" * self.size

    def deposit(self, n):
        if n < 0 or self.size + n > self.capacity:
            raise ValueError("Нельзя добавить столько печенья")

        self.size += n

    def withdraw(self, n):
        if n < 0 or n > self.size:
            raise ValueError("Нельзя забрать столько печенья")

        self.size -= n


if __name__ == "__main__":
    jar = Jar(12)
    jar.deposit(3)
    print(jar)
