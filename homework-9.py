from dataclasses import dataclass

# Task 1
class BankAccount:
    def __init__(self, owner, balance=0):
        self.__owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <=0:
            print("Deposit amount must be positive.")
            return
        
        self.__balance += amount
        print(f"Deposited ${amount}. New balance: ${self.__balance}.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        
        if amount > self.__balance:
            print("Insufficient funds.")
            return
        
        self.__balance -= amount
        print(f"Withdrew ${amount}. New balance: ${self.__balance}.")
    
    def get_balance(self):
        return self.__balance


# my_account = BankAccount("Sandro", 100)
# my_account.deposit(50)
# my_account.withdraw(30)
# print(my_account.get_balance())


# Task 2
class ShoppingCart:
    def __init__(self, items=None):
        self.items = items

    def __len__(self):
        return len(self.items)
    
    def __eq__(self, other):
        return len(self) == len(other)


# cart1 = ShoppingCart(["apple", "bread"])
# cart2 = ShoppingCart(["milk", "eggs"])
# print(len(cart1))
# print(cart1 == cart2)

# cart3 = ShoppingCart(["water"])
# print(cart1 == cart3)
# print(cart2 == cart3)

# cart4 = ShoppingCart(["tea", "sugar", "salt"])
# print(cart1 == cart4)
# print(cart3 == cart4)
# print(len(cart4))


# Task 3
@dataclass
class Book:
    title: str
    author: str
    year: int

    def is_classic(self):
        return self.year < 1970
    

# book1 = Book("Pride and Prejudice", "Jane Austen", 1813)
# book2 = Book("The Shining", "Stephen King", 1977)
# book3 = Book("1984", "George Orwell", 1949)

# print(book1.is_classic())
# print(book2.is_classic())
# print(book3.is_classic())

# print(book1)


# Task 4
class Person:
    def __init__(self, name):
        self.name = name
        print(f"Person {name} created")
    
    def __del__(self):
        print("Person removed")

# p = Person("Ana")
# del p


# Task 5
class Temperature:
    def __init__(self, celsius):
        self.__celsius = celsius

    @property
    def get_celsius(self):
        return self.__celsius
    
    @get_celsius.setter
    def set_celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero — not possible.")
        self.__celsius = value
    
    @property
    def get_fahrenheit(self):
        return (self.__celsius * 9/5) + 32


# t = Temperature(25)
# print(t.get_celsius)
# print(t.get_fahrenheit)

# t.set_celsius = 30
# print(t.get_celsius)
# print(t.get_fahrenheit)


# Task 6
class CustomList:
    def __init__(self, elements=None):
        self.elements = elements if elements is not None else []

    def __getitem__(self, index):
        return self.elements[index]

    def __setitem__(self, index, value):
        self.elements[index] = value

    def __iter__(self):
        return iter(self.elements)


# my_list = CustomList(["batman", "brad pitt", "gia suramelashvili"])

# print(my_list[0])

# my_list[2] = "someone better"
# print(my_list[2])

# for item in my_list:
#     print(item)


# Task 7
class Refrigerator:
    def __init__(self, items=None):
        self.items = items if items is not None else []

    def __contains__(self, item):
        return item in self.items

    def __str__(self):
        return f"Fridge with {len(self.items)} items"

    def __del__(self):
        print("Fridge unplugged")


# fridge = Refrigerator(["milk", "eggs", "cheese"])

# print("milk" in fridge)
# print("juice" in fridge)

# print(fridge)

# del fridge


# Task 8
class FunnyCalculator:
    def __add__(self, other):
        return "Why are you adding numbers? Just buy a calculator"

    def __mul__(self, other):
        return "Multiplication is too mainstream..."

    def __truediv__(self, other):
        return "Division? Let's just say infinity"

    def __rtruediv__(self, other):
        if self == 0:
            return "ZeroDivisionError? Nah, let's just say infinity"
        return "ZeroDivisionError? Nah, let's just say infinity"

    def __str__(self):
        return "I'm the funniest calculator in Python!"


# calc = FunnyCalculator()

# print(calc + 5)
# print(calc * 2)
# print(10 / calc)
# print(calc)
