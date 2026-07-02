from dataclasses import dataclass
from abc import ABC, abstractmethod

# Exc 1
# maze = [
#     ["S", ".", "#", ".", "."],
#     ["#", ".", "#", ".", "#"],
#     [".", ".", ".", ".", "."],
#     ["#", "#", "#", ".", "#"],
#     [".", ".", ".", ".", "E"]
# ]

# def find(symbol):
#     for r, row in enumerate(maze):
#         for c, cell in enumerate(row):
#             if cell == symbol:
#                 return (r, c)
    
#     return None

# start = find("S")
# end = find("E")

# moves = {
#     "up": (-1, 0),
#     "down": (1, 0),
#     "left": (0, -1),
#     "right": (0, 1)
# }

# def is_walkable(row, col):
#     if row < 0 or row >= len(maze):
#         return False
    
#     if col < 0 or col >= len(maze):
#         return False
    
#     return maze[row][col] != "#"


# position = start
# print('You start at "S"')


# while position != end:
#     direction = input("Which way? (up/down/left/right, write 'exit' to exit): ")

#     if direction == 'exit':
#         print('You exited')
#         break

#     dr, dc = moves[direction]

#     new_row, new_col = position[0] + dr, position[1] + dc

#     if is_walkable(new_row, new_col):
#         position = (new_row, new_col)
#         print('Right way')
#     else:
#         position = start
#         print('Wrong way')

# if position == end:
#     print('You won')


# Exc 2
# @dataclass
# class Skill:
#     name: str
#     power: int

# class Hero:
#     def __init__(self, name='Hero', max_health=100, skills=None, owner=''):
#         self.name = name
#         self.max_health = max_health
#         self.skills = skills if skills is not None else []
#         self.health = max_health
#         self.owner = owner

#     def is_alive(self):
#         return self.health > 0

#     def attack(self, opponent, skill):
#         opponent.health = max(0, opponent.health - skill.power)
#         return skill.power
    
#     def label(self):
#         return f"{self.owner} ({self.name})"
    
# class Giant(Hero):
#     def __init__(self, owner=''):
#         super().__init__("Giant", 160, [Skill("Boulder Throw", 24), Skill("Ground Slam", 30), Skill("Mighty Stomp", 18)], owner)

# class Fast(Hero):
#     def __init__(self, owner=""):
#         super().__init__("Fast", 90, [Skill("Quick Jab", 15), Skill("Lightning Dash", 20), Skill("Flurry Strike", 22)], owner)

# class Flexible(Hero):
#     def __init__(self, owner=""):
#         super().__init__("Flexible", 120, [Skill("Whip Kick", 20), Skill("Coil Strike", 22), Skill("Twist Throw", 18)], owner)

# class Achilles(Hero):
#     def __init__(self, owner=""):
#         super().__init__("Achilles", 130, [Skill("Spear Thrust", 26), Skill("Shield Bash", 20), Skill("Heel Strike", 31)], owner)

# class Pythonist(Hero):
#     def __init__(self, owner=""):
#         super().__init__("Pythonist", 110, [Skill("Venom Bite", 24), Skill("Constrict", 22), Skill("Fang Strike", 28)], owner)


# ROSTER = [Giant, Fast, Flexible, Achilles, Pythonist]


# def choose_fighter(player_label):
#     print(f"\n{player_label}, choose your fighter: ")
#     for i, cls in enumerate(ROSTER, start=1):
#         sample = cls()
#         print(f"{i}. {sample.name:10} health {sample.max_health}")
#     choice = int(input("Enter number: ")) - 1
#     fighter = ROSTER[choice](player_label)
#     print(f"{player_label} chose {fighter.name}!")
#     return fighter

# def choose_skill(fighter):
#     print(f"\n{fighter.label()} — pick a skill:")
#     for i, skill in enumerate(fighter.skills, start=1):
#         print(f"  {i}. {skill.name:14} ({skill.power} dmg)")
#     choice = int(input("Choose a skill: ")) - 1
#     return fighter.skills[choice]

# def play():
#     print("=== FIGHT! ===")
#     p1 = choose_fighter("Player 1")
#     p2 = choose_fighter("Player 2")

#     attacker, defender = p1, p2
#     while p1.is_alive() and p2.is_alive():
#         print(f"\n--- {attacker.label()}'s turn ---")
#         print(f"{p1.label()}: {p1.health} HP   |   {p2.label()}: {p2.health} HP")

#         skill = choose_skill(attacker)
#         damage = attacker.attack(defender, skill)
#         print(f"\n{attacker.label()} used {skill.name} → {damage} damage!")
#         print(f"{defender.label()} now has {defender.health} HP.")

#         if not defender.is_alive():
#             print(f"\n{attacker.label()} wins the fight!")
#             break

#         attacker, defender = defender, attacker


# play()


# Exc 3
# class Earth(ABC):
#     def __init__(self, name, enegry = 100):
#         self.name = name
#         self.__energy = enegry

#     @property
#     def energy(self):
#         return self.__energy
    
#     def consume(self, amount):
#         self.__energy = min(100, self.__energy + amount)

#     def spend(self, amount):
#         self.__energy = max(0, self.__energy - amount)
    
#     @abstractmethod
#     def describe(self):
#         pass

# class Animal(Earth):
#     def describe(self):
#         return f"{self.name} is an animal that roams the Earth."


# class Plant(Earth):
#     def describe(self):
#         return f"{self.name} is a plant rooted in the Earth."


# class Thinker:
#     def think(self):
#         return f"{self.name} ponders the meaning of it all."


# class Human(Earth, Thinker):  
#     def describe(self): 
#         return f"{self.name} is a human who reshapes the Earth."

# human = Human("Alice")
# print(human.describe())


# Exc 4
ingredients = ["bat", "feather", "apple", "flower", "water"]

recipes = {
    frozenset(["apple", "water"]): "Apple Juice",
    frozenset(["flower", "water"]): "Flower Tea",
    frozenset(["feather", "water"]): "Quill Ink",
    frozenset(["bat", "water"]): "Murky Brew",
    frozenset(["apple", "flower"]): "Apple Blossom",
    frozenset(["apple", "feather"]): "Floating Apple",
    frozenset(["apple", "bat"]): "Poison Apple",
    frozenset(["flower", "feather"]): "Pollen Puff",
    frozenset(["flower", "bat"]): "Moonflower",
    frozenset(["feather", "bat"]): "Night Wings",
}

def cook(a, b):
    return recipes.get(frozenset([a, b]))

def choose_ingredient(prompt):
    print(prompt)
    for i, item in enumerate(ingredients, start=1):
        print(f"  {i}. {item}")
    choice = int(input("Enter number: ")) - 1
    return ingredients[choice]

def combination():
    print("pick 2 ingredients to cook!")
    first = choose_ingredient("\nFirst ingredient: ")
    second = choose_ingredient("\nSecond ingredient: ")

    if first == second:
        print("\nYou need two different ingredients!")
        return

    result = cook(first, second)
    print(f"\n{first} + {second} = {result}!")


combination()


# Exc 5
class Transport(ABC):
    def __init__(self, fuel, speed, capacity):
        self.__fuel = fuel
        self.speed = speed
        self.capacity = capacity

    @property
    def fuel(self):
        return self.__fuel
    
    def _burn(self, amount):
        self.__fuel = max(0, self.__fuel - amount)

    @abstractmethod
    def move(self):
        pass


class Car(Transport):
    def move(self, distance):
        used = distance * 0.1
        self._burn(used)
        return f"Car drives {distance} km (-{used:.1f} fuel) -> {self.fuel:.1f} left"
    
class Bus(Transport):
    def move(self, distance):
        used = distance * 0.3
        self._burn(used)
        return f"Bus drives {distance} km (-{used:.1f} fuel) -> {self.fuel:.1f} left"
    
class Bike(Transport):
    def move(self, distance):
        return f"Bike pedals {distance} km (-0 fuel) -> {self.fuel:.1f} left"


