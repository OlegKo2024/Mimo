"""
Do we need parentheses when returning multiple values? No, just return followed by the values.
"""
def get_scores_data(scores_list):
  highest_score = max(scores_list)
  lowest_score = min(scores_list)
  return highest_score, lowest_score

scores = [31, 17, 80]
data = get_scores_data(scores)
print(data)                             # (80, 17)
highest = data[0]
smallest = data[1]

print(f"highest score: {highest}")      # highest score: 80
print(f"smallest score: {smallest}")    # smallest score: 17


def get_top_three(players):
    return players[0], players[1], players[2]

players = ["Sue", "Ed", "Ann", "Ty"]

top_three = get_top_three(players)
print(top_three)                        # ('Sue', 'Ed', 'Ann')

print(f'Top player: {top_three[0]}')    # Top player: Sue


def form_team(players):
    teamu = []
    teamu.append(players[0])
    teamu.append(players[2])
    return teamu

players = ["Sue", "Ed", "Ann", "Ty"]

team = form_team(players)
print(team)                             # ['Sue', 'Ann']
team[0] = "Chloe"                       # замена в списке
print(team)                             # ['Chloe', 'Ann']

"""
Inside form_team(), a list is created and stored in variable teamu
The function returns the list object itself (not the variable name)
Outside the function, we assign this returned list to a new variable called team
Now team and the original teamu (which no longer exists outside the function) both refers to the same list object
"""

print('Check Age')
def check_age(age):
    can_drive = age >= 18
    return age, can_drive   # (17, False)

print(check_age(17))        # (17, False)


def analyze_profit(gains, expenses, mean):
    profit = gains - expenses
    after_taxes = 0.85 * profit
    above_mean = profit > mean
    return profit, after_taxes, above_mean

print(analyze_profit(10000, 5000, 1000))  # (5000, 4250.0, True)

"""
A tuple is an immutable data type, making it a valid and common choice for a dictionary key. This immutability ensures 
the key's hash value remains constant, which is essential for efficient dictionary operations."""

members_count = {
    ("Sai", "Chloe", "Yumi"): 3
}
print(members_count)        # {('Sai', 'Chloe', 'Yumi'): 3}

winner_scores = {
  "first": ("Ted", 50),
  "second": ("Jess", 47)
}
print(winner_scores)        # {'first': ('Ted', 50), 'second': ('Jess', 47)}

type_values = {
    "str": "okay",
    "int": 5,
    "float": 5.05,
    "tulip": ('you', 'me'),
    "percentage": '5%'
}
print(type_values)      # {'str': 'okay', 'int': 5, 'float': 5.05, 'tulip': ('you', 'me'), 'percentage': '5%'}
print(len(type_values)) # 5

"""
We access dictionary values by their key, like here with  "name"
"""
actor_bio = {
 "name": "Bill Murray",
 "known for": ["Lost in Translation", "Rushmore"]
}

print(actor_bio["name"])                    # Bill Murray - accessed by key

print('GET THEM ALL')

player_scores = {
    "ann": 13,
    "michael": 20,
    "ava": 34
}

print("\nAll")
print(player_scores)                # {'ann': 13, 'michael': 20, 'ava': 34}
print(player_scores.items())        # dict_items([('ann', 13), ('michael', 20), ('ava', 34)])
print(list(player_scores.items()))  # [('ann', 13), ('michael', 20), ('ava', 34)]
for key, value in player_scores.items():
    print(key, value, end=" ")      # ann 13 michael 20 ava 34

print("\nAll keys:")
print(player_scores.keys())         # dict_keys(['ann', 'michael', 'ava'])
print(list(player_scores.keys()))   # ['ann', 'michael', 'ava']
for player in player_scores.keys(): # перебирает ключи
    print(player, end=" ")          # ann michael ava - выводит ключи
for player in player_scores:        # перебирает ключи
    print(player, end=" ")          # ann michael ava - выводит ключи

print(*player_scores.keys())        # ann michael ava - распаковал

print("\nAll values:")
print(player_scores.values())       # dict_values([13, 20, 34])
print(list(player_scores.values())) # [13, 20, 34]
print(player_scores.get('ann'))     # 13
print(player_scores.get('an'))      # None
for value in player_scores.values():
    print(value, end=" ")           # 13 20 34
for player in player_scores:                    # перебирает ключи
    print(player_scores[player], end=" ")       # 13 20 34 - accessed by key player

print(*player_scores.values())      # распаковал 13 20 34


winner_scores = {
  "first": ("Ted", 50),
  "second": ("Jess", 47)
}
for winner in winner_scores:
  print(winner_scores[winner])              # ('Ted', 50) ('Jess', 47)

  personal_data = {
      "name": "Mac Miller",
      "telephone": "0047865791"
  }

print("name" in personal_data)    # True - to check if a dictionary contains a certain key - the same as with lists

stock = {
    "S": 17,
    "M": 30,
    "L": 20
}

has_XS = "XS" in stock
print(has_XS)                       # False

stock = {"dresses": 25, "t-shirts": 50, "jeans": 1}

print(stock)                        # {'dresses': 25, 't-shirts': 50, 'jeans': 1}
stock.pop("jeans")
print(stock)                        # {'dresses': 25, 't-shirts': 50}
for key in stock:
    print(key, end=' ')             # dresses t-shirts
for key in stock:
    print(stock[key], end=' ')      # 25 50


import random

suits = ["♥", "♦", "♣", "♠"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

# Вариант 1: Без параметров (зависимость от глобальных переменных)
def create_deck():
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append((suit, rank))
    random.shuffle(deck)
    return deck

print("First Run", create_deck())       # First Run [('♠', '6'), ('♦', '9'), ('♠', '10') ...

# Вариант 2: C параметрами (явные зависимости)
# Для серьезной разработки рекомендую вариант 2 (с параметрами). Код более: Тестируемым, Гибким, Понятным, Надежным
# Вариант 1 подходит только для самых простых случаев, когда вы уверены, что код не будет развиваться.
def create_deck_(set_of_suits, set_of_ranks):
    deck = []
    for suit in set_of_suits:
        for rank in set_of_ranks:
            deck.append((suit, rank))
    random.shuffle(deck)
    # print(f'Cards: {len(deck)}')
    return deck

get_deck_ = create_deck_(suits, ranks)
print("Second Run", get_deck_)          # Second Run [('♥', '9'), ('♦', '5'), ('♦', 'K')

def draw_card(deck, cards_to_draw):
    cards_drawn = []
    for _ in range(cards_to_draw):
        cards_drawn.append(deck.pop())
    return cards_drawn, deck

deck = create_deck()
print(deck)                             # [('♦', '10'), ('♥', '7'), ('♦', '7'), ('♠', 'K')
print(len(deck))                        # 52

# while True:
#   # print(f"Cards left: {len(deck)}")
#   drawn_card = draw_card(deck)
#   hand = drawn_card[0]
#   deck = drawn_card[1]
#   print(hand)
#   print(deck)
#   if len(deck) == 0:
#     break

import random

suits = ["♥", "♦", "♣", "♠"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

def create_deck_fin():
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append((suit, rank))
    random.shuffle(deck)
    return deck

def draw_card_fin(deck, cards_to_draw):
    cards_drawn = []
    for _ in range(cards_to_draw):
        cards_drawn.append(deck.pop())
    return cards_drawn, deck            # cards_drawn - список из INPUT карт и deck - обновленный список из DECK MINUS INPUT карт

deck = create_deck_fin()

while len(deck) > 0:
    num_cards = int(input('How many cards do you want to draw: '))
    if num_cards > len(deck):
        print(f'There are {len(deck)} cards in the deck')
        continue
    else:
        cards_drawn, deck = draw_card_fin(deck, num_cards)      # 1. вызов функции draw_card_fin(deck, num_cards) и 2. распаковка кортежа cards_drawn, deck
                                                                # Первый элемент кортежа [('♥', '10'), ('♠', 'J')] присваивается переменной cards_drawn
                                                                # Второй элемент кортежа [('♥', 'A'), ('♦', 'K'), ('♣', 'Q')] присваивается переменной deck
        print(cards_drawn[0])   # ('♠', '8')
        print(cards_drawn[0:])  # [('♠', '8'), ('♦', '9')]
        print(cards_drawn)      # [('♠', '8'), ('♦', '9')]
print('We are out of cards')
"""
Если print(cards_drawn[0:]) внутри else:, как выше:
    Печатает карты ТОЛЬКО когда num_cards <= len(deck)
    Если игрок запросил слишком много карт, принт не выполняется
Если print(cards_drawn[0:]) на уровне else:
    Печатает карты ВСЕГДА когда доходит до этой строки
    НО! Из-за continue в if мы не доходим до print
"""


user_answers = ["yes", "yes", "no", "yes"]
user_answers[0] = 'maybe'
print(user_answers)     # ['maybe', 'yes', 'no', 'yes']

answer_options = {"yes", "no"}
# answer_options[0] = 'maybe'     TypeError: 'set' object does not support item assignment
# Unlike lists, sets like answer_options are unordered, meaning that set elements don't have indices.

# Since sets don't have indices, we can only check if a set contains an element like "no" with the in keyword.
print("no" in answer_options)   # True

if "no" in answer_options:
    print(True)

answer_options = {"yes", "no"}
contains_no = "no" in answer_options
contains_maybe = "maybe" in answer_options
print(contains_no)              # True
print(contains_maybe)           # False

for answer in answer_options:
    print(answer, end=" ")      # no yes

options = {'answer_yes': 'yes', 'answer_no': 'no'}
if 'answer_yes' in options:
    print('Found')
