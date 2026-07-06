# Task 1
class Calculator:
    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b


# Task 2
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance


# Task 3
def get_status(response):
    if "status" not in response:
        raise KeyError("'status' key not found in response")
    return response["status"]


# Task 4
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


# Task 5
def check_login(username, password, users):
    if username not in users:
        raise ValueError("User does not exist")
    if users[username] != password:
        raise ValueError("Incorrect password")
    return True


# Task 6
def is_valid_email(email):
    return "@" in email and "." in email