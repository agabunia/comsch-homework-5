import unittest
from homework_12 import Calculator
from homework_12 import BankAccount
from homework_12 import get_status
from homework_12 import celsius_to_fahrenheit
from homework_12 import check_login
from homework_12 import is_valid_email


# Task 1
class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(5, 3), 2)
        self.assertEqual(self.calc.subtract(0, 4), -4)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(4, 3), 12)
        self.assertEqual(self.calc.multiply(-2, 5), -10)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(9, 3), 3)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)


if __name__ == "__main__":
    unittest.main()



# Task 2
class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount(100)   # each test starts with a balance of 100

    def test_correct_balance(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 120)

    def test_deposit_negative_raises(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-20)

    def test_withdraw_more_than_balance_raises(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(500)


if __name__ == "__main__":
    unittest.main()



# Task 3
class TestGetStatus(unittest.TestCase):

    def setUp(self):
        self.valid_response = {"status": "ok", "code": 200}

    def test_returns_status_value(self):
        self.assertEqual(get_status(self.valid_response), "ok")

    def test_missing_status_raises(self):
        with self.assertRaises(KeyError):
            get_status({"code": 404})


if __name__ == "__main__":
    unittest.main()



# Task 4
class TestCelsiusToFahrenheit(unittest.TestCase):

    def test_freezing_point(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)

    def test_boiling_point(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)

    def test_body_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(37), 98.6)

    def test_negative_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40.0)


if __name__ == "__main__":
    unittest.main()



# Task 5
class TestCheckLogin(unittest.TestCase):

    def setUp(self):
        self.users = {"alice": "pass123", "bob": "qwerty"}

    def test_correct_login(self):
        self.assertTrue(check_login("alice", "pass123", self.users))

    def test_unknown_user_raises(self):
        with self.assertRaises(ValueError):
            check_login("charlie", "whatever", self.users)

    def test_wrong_password_raises(self):
        with self.assertRaises(ValueError):
            check_login("alice", "wrongpass", self.users)


if __name__ == "__main__":
    unittest.main()



# Task 6
class TestIsValidEmail(unittest.TestCase):

    def test_valid_emails(self):
        valid = ["user@example.com", "john.doe@company.org", "a@b.co"]
        for email in valid:
            with self.subTest(email=email):
                self.assertTrue(is_valid_email(email))

    def test_invalid_emails(self):
        invalid = ["userexample.com", "user@examplecom", "plainstring"]
        for email in invalid:
            with self.subTest(email=email):
                self.assertFalse(is_valid_email(email))


if __name__ == "__main__":
    unittest.main()