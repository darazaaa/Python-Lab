import unittest

from cookie_jar import Jar


class TestJar(unittest.TestCase):
    def test_init(self):
        jar = Jar()

        self.assertEqual(jar.capacity, 12)
        self.assertEqual(jar.size, 0)

        with self.assertRaises(ValueError):
            Jar(-1)

    def test_str(self):
        jar = Jar()
        self.assertEqual(str(jar), "")

        jar.deposit(3)
        self.assertEqual(str(jar), "🍪🍪🍪")

    def test_deposit(self):
        jar = Jar(5)
        jar.deposit(3)

        self.assertEqual(jar.size, 3)

        with self.assertRaises(ValueError):
            jar.deposit(-1)

        with self.assertRaises(ValueError):
            jar.deposit(3)

    def test_withdraw(self):
        jar = Jar(5)
        jar.deposit(4)
        jar.withdraw(2)

        self.assertEqual(jar.size, 2)

        with self.assertRaises(ValueError):
            jar.withdraw(-1)

        with self.assertRaises(ValueError):
            jar.withdraw(3)

    def test_empty_jar_and_full_capacity(self):
        jar = Jar(2)
        jar.deposit(2)
        self.assertEqual(jar.size, jar.capacity)
        self.assertEqual(str(jar), "🍪🍪")


if __name__ == "__main__":
    unittest.main()
