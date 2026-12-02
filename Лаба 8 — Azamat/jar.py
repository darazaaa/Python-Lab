"""Личная реализация банки печенья для лабораторной работы Азамата."""


class Jar:
    """Хранит печенье и не позволяет выйти за заданную вместимость."""
    def __init__(self, capacity=12):
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies must be a non-negative integer")
        if self._size + n > self._capacity:
            raise ValueError("Exceeds cookie jar capacity")
        self._size += n

    def withdraw(self, n):
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies must be a non-negative integer")
        if self._size - n < 0:
            raise ValueError("Not enough cookies in the jar")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
