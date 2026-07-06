import pytest
from homework_12 import Calculator
from homework_12 import BankAccount
from homework_12 import get_status
from homework_12 import celsius_to_fahrenheit
from homework_12 import check_login
from homework_12 import is_valid_email


# Task 1
@pytest.fixture
def calc():
    return Calculator()


def test_add(calc):
    assert calc.add(2, 3) == 5
    assert calc.add(-1, 1) == 0

def test_subtract(calc):
    assert calc.subtract(5, 3) == 2
    assert calc.subtract(0, 4) == -4

def test_multiply(calc):
    assert calc.multiply(4, 3) == 12
    assert calc.multiply(-2, 5) == -10

def test_divide(calc):
    assert calc.divide(10, 2) == 5
    assert calc.divide(9, 3) == 3

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(10, 0)


# Task 2
@pytest.fixture
def account():
    return BankAccount(100)


def test_correct_balance(account):
    account.deposit(50)
    assert account.balance == 150
    account.withdraw(30)
    assert account.balance == 120

def test_deposit_negative_raises(account):
    with pytest.raises(ValueError):
        account.deposit(-20)

def test_withdraw_more_than_balance_raises(account):
    with pytest.raises(ValueError):
        account.withdraw(500)


# Task 3
@pytest.fixture
def valid_response():
    return {"status": "ok", "code": 200}


def test_returns_status_value(valid_response):
    assert get_status(valid_response) == "ok"

def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_status({"code": 404})


# Task 4
def test_freezing_point():
    assert celsius_to_fahrenheit(0) == pytest.approx(32.0)

def test_boiling_point():
    assert celsius_to_fahrenheit(100) == pytest.approx(212.0)

def test_body_temperature():
    assert celsius_to_fahrenheit(37) == pytest.approx(98.6)

def test_negative_temperature():
    assert celsius_to_fahrenheit(-40) == pytest.approx(-40.0) 


# Task 5
@pytest.fixture
def users():
    return {"alice": "pass123", "bob": "qwerty"}


def test_correct_login(users):
    assert check_login("alice", "pass123", users) is True

def test_unknown_user_raises(users):
    with pytest.raises(ValueError):
        check_login("charlie", "whatever", users)

def test_wrong_password_raises(users):
    with pytest.raises(ValueError):
        check_login("alice", "wrongpass", users)


# Task 6
@pytest.mark.parametrize("email", [
    "user@example.com",
    "john.doe@company.org",
    "a@b.co",
])
def test_valid_emails(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize("email", [
    "userexample.com",
    "user@examplecom",
    "plainstring",
])
def test_invalid_emails(email):
    assert is_valid_email(email) is False