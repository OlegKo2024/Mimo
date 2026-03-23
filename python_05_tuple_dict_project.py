import random

suits = ["♥", "♦", "♣", "♠"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


def create_deck():
  deck = []
  for suit in suits:
    for rank in ranks:
      deck.append((suit, rank))
  random.shuffle(deck)
  return deck


def draw_card(deck, num_cards):
  cards_drawn = []
  for _ in range(num_cards):          # Планируем взять num_cards карт
    if deck:                          # Если в колоде еще есть карты - Checks if deck is not empty. This is equivalent to: if len(deck) > 0:
      cards_drawn.append(deck.pop())  # Берем одну карту за картой num_cards кол-во раз, на сколько хватает. То есть до опустошения.
    else:                             # ... и если колода ПУСТАЯ, то что не хватает забываем.
      break                           # Досрочно выходим из цикла
  return cards_drawn, deck


deck = create_deck()


def show_card(card):
  rank = card[1]
  suit = card[0]

  # Определяем пробелы для выравнивания
  left_space = " " if len(rank) == 1 else ""
  right_space = " " if len(rank) == 1 else ""

  print(f"""
  +-------+
  |{rank}{left_space}      |
  |       |
  |   {suit}   |
  |       |
  |      {right_space}{rank}|
  +-------+
  """)

while len(deck) > 0:
  num_cards = int(input('How many cards do you want to draw: '))
  cards_drawn, deck = draw_card(deck, num_cards)
  for card in cards_drawn:
    show_card(card)
print('We are out of cards')
