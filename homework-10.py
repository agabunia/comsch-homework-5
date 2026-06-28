import random

# Exc 1
# class Character:
#     def __init__(self, name, health, power):
#         self.name = name
#         self.health = health
#         self.power = power
    
#     def beats(self, other):
#         return False

#     def attack(self, other_character):
#         if self.beats(other_character):
#             print(f"{self.name} wins against {other_character.name}!")
#         else:
#             print(f"{self.name} loses against {other_character.name}.")
    

# class Warrior(Character):
#     def __init__(self, name, health, power):
#         super().__init__(name, health, power)
    
#     def beats(self, other):
#         return isinstance(other, Mage)
    
# class Mage(Character):
#     def __init__(self, name, health, power):
#         super().__init__(name, health, power)
    
#     def beats(self, other):
#         return isinstance(other, Archer)
    
# class Archer(Character):
#     def __init__(self, name, health, power):
#         super().__init__(name, health, power)
    
#     def beats(self, other):
#         return isinstance(other, Warrior)
    

# warrior = Warrior("Conan", 100, 20)
# mage = Mage("Gandalf", 80, 15)
# archer = Archer("Legolas", 90, 18)

# warrior.attack(mage)
# mage.attack(archer)
# archer.attack(warrior)


# Exc 2
# class Monster:
#     def __init__(self, name, level):
#         self.name = name
#         self.level = level
    
#     @classmethod
#     def create_from_level(cls, level):
#         friendly_names = [
#             "James P. 'Sulley' Sullivan", "Mike Wazowski", "Boo", "Randall Boggs", "Henry J. Waternoose III"
#             "Abigail Hardscrabble", "Frank McCay", "Derek Knight", "Don Carlton", "Terri and Terry Perry"    
#         ]
#         name = random.choice(friendly_names)

#         if level < 3:
#             return cls(name, level)
#         elif level <= 7:
#             return cls(name, level * 3)
#         else:
#             return cls(name, level * 10)
    
#     def __str__(self):
#         return f"{self.name}, level: {self.level}"


# monsters = [Monster.create_from_level(level) for level in range(1, 11)]

# for monster in monsters:
#     print(monster)


# Exc 3
# class SlotMachine:
#     def __init__(self, symbols):
#         self.symbols = symbols
    
#     @staticmethod
#     def generate_symbol(symbols):
#         return random.choice(symbols)
    
#     @classmethod
#     def from_difficulty(cls, level):
#         if level <= 1:
#             pool = ['S', 'A', 'B']
#         elif level <= 2:
#             pool = ['S', 'A', 'B', 'C', 'D']
#         else:
#             pool = ['S', 'A', 'B', 'C', 'D', 'E', 'F']
#         return cls(pool)
    
#     def spin(self):
#         reels = [SlotMachine.generate_symbol(self.symbols) for _ in range(3)]

#         print(f"Result: {reels[0]} | {reels[1]} | {reels[2]}")
#         if reels[0] == reels[1] == reels[2]:
#             print("All three match — you win!")
#         else:
#             print("No match — try again.")
#         return reels


# print("--- Easy machine ---")
# easy = SlotMachine.from_difficulty(1)
# for _ in range(3):
#     easy.spin()

# print("\n--- Hard machine ---")
# hard = SlotMachine.from_difficulty(3)
# for _ in range(3):
#     hard.spin()


# Exc 4
# class Hero:
#     def __init__(self, name, health = 100, score = 0):
#         self.name = name
#         self.__health = health
#         self.__score = score

#     @property
#     def health(self):
#         return self.__health
    
#     @property
#     def score(self):
#         return self.__score
        
#     @classmethod
#     def from_name(cls, name):
#         return cls(name)


#     @staticmethod
#     def random_event():
#         events = [
#             ("found treasure", "score", 20),
#             ("fought a goblin", "health", -15),
#             ("rested at an inn", "health", 10),
#             ("solved a riddle", "score", 30),
#             ("stepped on a trap", "health", -25),
#         ]

#         return random.choice(events)

#     def apply_event(self, event):
#         description, kind, amount = event

#         if kind == 'health':
#             self.__health += amount
#         else:
#             self.__score += amount
        
#         print(f"{self.name} {description}: {kind} {amount}, (health={self.__health}, score={self.__score})")


# class SuperHero(Hero):
#     def __init__(self, name, power, health=100, score=0):
#         super().__init__(name, health, score)
#         self.power = power

#     def use_power(self):
#         print(f"{self.name} uses {self.power}!")

# hero = SuperHero("Aria", "Healing Light")

# print(f"{hero.name} enters the dungeon with {hero.health} health!\n")

# turn = 1
# while hero.health > 0:
#     print(f"--- Turn {turn} ---")
#     event = Hero.random_event()
#     hero.apply_event(event)

#     if turn % 3 == 0:
#         hero.use_power()

#     turn += 1
#     print()

# print(f"{hero.name} has fallen at turn {turn-1}. Final score: {hero.score}")


# Exc 5
class Card:
    def __init__(self, rank, suit):
        self.rank = rank  # e.g. "A", "7", "K"
        self.suit = suit  # e.g. "♠", "♥", "♦", "♣"
    
    def __repr__(self):
        return f"{self.rank}{self.suit}" # so a card prints as "7♥", not gibberish

class Deck:
    def __init__(self, cards):
        self.__cards = cards

    @classmethod
    def create_standard_deck(cls):
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
        suits = ["♠", "♥", "♦", "♣"]
        cards = [Card(rank, suit) for suit in suits for rank in ranks]
        return cls(cards)
    
    @staticmethod
    def shuffle(cards):
        random.shuffle(cards)
        return cards

    def deal(self, n):
        hand = self.__cards[:n]
        self.__cards = self.__cards[n:]
        return hand
    
    def cards_left(self):
        return len(self.__cards)
    

def has_simple_combination(hand):
    ranks = [card.rank for card in hand]
    for rank in ranks:
        if ranks.count(rank) >= 2:
            return True
    return False


deck = Deck.create_standard_deck()
print("Cards in deck:", deck.cards_left())

hand = deck.deal(5)  
print("Your hand:", hand)
print("Cards left:", deck.cards_left())

if has_simple_combination(hand):
    print("You have a simple combination (a pair)!")
else:
    print("No combination — just high cards.")