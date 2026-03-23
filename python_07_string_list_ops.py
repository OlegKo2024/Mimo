
new_users = "Ann Jon Alex"

users_list = new_users.split()      # .split(' ') то же самое, разделение по пробелу
print(users_list)                   # ['Ann', 'Jon', 'Alex']

new_users = "Ann/Jon/Alex"

users_list = new_users.split("/")   # split по косой черте
print(users_list)                   # ['Ann', 'Jon', 'Alex']

new_list = ' '.join(users_list)
print(new_list)                     # Ann Jon Alex

new_list = '-'.join(users_list)
print(new_list)                     # Ann-Jon-Alex

"""Sometimes we'll need to update data inside a string without creating a whole new string
We can replace a part of a string stored inside a variable by first coding the variable's name and the instruction replace()."""

special = "Today's special is pasta"

new_special = special.replace("pasta","pizza")  # Today's special is pizza
print(new_special)  # Today's special is pizza

special = special.replace("pasta","pizza")  # reassign the original variable to the updated string by coding special
print(special)      # Today's special is pizza
special = special.replace("pizza","bread")
print(special)      # Today's special is bread

"""sort() - Метод (изменяет исходный объект)"""
# Работает ТОЛЬКО со списками
numbers = [3, 1, 4, 1, 5, 9, 2]
numbers.sort()  # Изменяет исходный список
print(numbers)  # [1, 1, 2, 3, 4, 5, 9] - оригинал изменен!

"""sorted() - Функция (создает новый объект)"""
# Работает с ЛЮБОЙ итерируемой последовательностью
numbers = [3, 1, 4, 1, 5, 9, 2]
new_numbers = sorted(numbers)  # Создает новый список

print(numbers)      # [3, 1, 4, 1, 5, 9, 2] - оригинал не изменен
print(new_numbers)  # [1, 1, 2, 3, 4, 5, 9] - новый объект

# Работает со списками, кортежами, строками и т.д.
text = "hello"
sorted_text = sorted(text)  # ['e', 'h', 'l', 'l', 'o']
print(sorted_text)

"""Практическое правило:
Методы (вызываемые как obj.method()) часто мутируют объект
Функции (вызываемые как function(obj)) часто создают новый объект
Строки - ВСЕ методы возвращают новые строки (строки неизменяемы)"""

"""
Classification of Functions/Methods by Behavior:
1. Mutating Methods (change the object in-place)
    # Lists
    lst = [1, 2, 3]
    lst.append(4)      # [1, 2, 3, 4]
    lst.insert(1, 5)   # [1, 5, 2, 3, 4]
    lst.remove(2)      # [1, 5, 3, 4]
    lst.reverse()      # [4, 3, 5, 1]
    lst.sort()         # [1, 3, 4, 5]
    
    # Dictionaries
    dct = {'a': 1}
    dct.update({'b': 2})  # {'a': 1, 'b': 2}
    
    # Sets
    s = {1, 2, 3}
    s.add(4)           # {1, 2, 3, 4}
    
2. Non-mutating Functions (create new objects)
    # # Strings
    # text = "  Hello  "
    # new_text = text.strip()    # "Hello" - new object
    # upper_text = text.upper()  # "  HELLO  " - new object
    
    # # Lists
    # lst = [1, 2, 3]
    # new_lst = sorted(lst)      # [1, 2, 3] - new list
    # reversed_lst = list(reversed(lst))  # [3, 2, 1] - new list
     
    # # Any sequences
    # reversed_str = ''.join(reversed("hello"))  # "olleh" - new string"""

print('List Comprehensions')
"""The list comprehension creating halved_lc is an equivalent, but more compact version of the code creating halved_loop
A list comprehension is a way to create a new list like halved by applying an expression on each element of an existing list, like prices
Like with any for loop, price is the variable that holds the list elements one by one, while prices is the list we're looping over
At the beginning of the list comprehension, we write an expression to apply on each element, like halving each price with price/2
By assigning a list comprehension to a variable like halved, we are actually saving the resulting list into the variable"""

prices = [10, 38, 40, 58, 62]

halved_lc = [price/2 for price in prices]
print(halved_lc)    # [5.0, 19.0, 20.0, 29.0, 31.0]

halved_loop = []
for price in prices:
  half_price = price/2
  halved_loop.append(half_price)

print(halved_loop)  # [5.0, 19.0, 20.0, 29.0, 31.0]

ages = [15, 20, 19]

can_drive = [age >= 18 for age in ages]   # Create a list of booleans
print(can_drive)  # [False, True, True]

"""We can use a list comprehension to create a new list by applying a function like halve() to each element of an existing list like prices"""

prices = [10, 22, 30, 40, 58, 62]

def halve(num):
  return num/2

halved = [halve(price) for price in prices]
print(halved)   # [5.0, 11.0, 15.0, 20.0, 29.0, 31.0]

"""Functions are useful when we want to apply more expressions, like removing the tax before halving the price
Functions are useful when we want to apply more expressions, like removing the tax before halving the price."""
def halve(num):
  no_tax = int(0.85 * num)
  return no_tax / 2

halved = [halve(price) for price in prices]
print(halved)   # [4.0, 9.0, 12.5, 17.0, 24.5, 26.0]

authors = ["Virginia Woolf", "John Steinbeck"]
def add_comma(name):
  parts = name.split(" ")
  return parts[1] + ", " + parts[0]

authors_update = [add_comma(name) for name in authors]
print(authors_update)   # ['Woolf, Virginia', 'Steinbeck, John']

scores = [40, 12, 83]

def passed(score):
  score += 10
  return score > 90

passing_scores = [passed(score) for score in scores]
print(passing_scores)   # [False, False, True]

def passed_00(score):
  with_bonus = score + 10
  return with_bonus > 90

passing_scores = [passed_00(score) for score in scores]
print(passing_scores)   # [False, False, True]


def passed_01(score):
  with_bonus = score + 10
  passed = with_bonus > 90
  return passed

passing_scores = [passed_01(score) for score in scores]
print(passing_scores)   # [False, False, True]

print('Filtering with if statements')
"""We can use list comprehensions to create a new list by filtering elements of an existing one, like creating a list of high_scores
When using a conditional, the order is starting with the expression, followed by the for loop, and finishing with the if statement"""

scores = [12, 47, 30, 29, 19, 35]

high_scores = [score for score in scores if score > 20]
print(high_scores)    # [47, 30, 29, 35]
half_score = [score/2 for score in scores if score > 20]
print(half_score)     # [23.5, 15.0, 14.5, 17.5]

websites = ["nytimes.com", "lemonde.fr", "economist.com"]

french = [website
for website in websites if website.count(".fr") == 1]
print(french)   # ['lemonde.fr']

french = [website
for website in websites if ".fr" in website]
print(french)   # ['lemonde.fr']

humidity_percent = [40, 35, 20, 70]

ideal = [level for level in humidity_percent if level >= 30 and level <= 50]  # or if 30 <= level <= 50

print(ideal)  # [40, 35]

bundle = ["vanilla latte", "vanilla scone"]

new_bundle = []
for item in bundle:
  update = item.replace("vanilla", "matcha")
  new_bundle.append(update)

new_bundle = [item.replace("vanilla", "matcha") for item in bundle]

print(new_bundle)   # ['matcha latte', 'matcha scone']
print(new_bundle)   # ['matcha latte', 'matcha scone']

passwords = ["012345", "Xhf!%m0&&"]

def is_valid(password):
  percent = password.count("%") > 0
  and_sign = password.count("&") > 0
  return percent and and_sign

valid = [is_valid(password) for password in passwords]
print(valid)    # [False, True]

networks = ["open-WIFI", "guest", "Wi-Fly"]

open_networks = [wifi for wifi in networks if wifi.count("open") == 1]
print(open_networks)    # ['open-WIFI']

data = [
  (749.17, "Investment Return"),
  (-11.54, "Utilities"),
  (-247.58, "Online Shopping"),
  (981.17, "Investment Return"),
  (-410.65, "Rent"),
  (310.60, "Rent"),
  (563.70, "Gift"),
  (220.79, "Salary"),
  (-49.85, "Car Maintenance"),
  (308.49, "Salary"),
  (-205.55, "Car Maintenance"),
  (870.64, "Salary"),
  (-881.51, "Utilities"),
  (518.14, "Salary"),
  (-264.66, "Groceries")
]

def print_transactions(transactions):
  for transaction in transactions:
    print(transaction)                  # кортеж (749.17, 'Investment Return')
    amount, statement = [item for item in transaction]    # Избыточно: создает лишний список: [749.17, "Investment Return"], затем распаковывает
    # Списковые выражения полезны, когда нужно фильтровать или преобразовывать элементы, но для простой распаковки они излишни.
    print(amount, statement)            # 749.17 Investment Return
    amount, statement = transaction     # распаковали - не надо [item for item in transaction]
    print(f"${amount} - {statement}")   # $749.17 - Investment Return

def print_summary(transactions):
  deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]    # или: deposits = [amount for amount, category in transactions if amount >= 0]
  withdrawals = [amount for amount, category in transactions if amount < 0]
  total_deposits = sum(deposits)
  total_withdrawals = sum(withdrawals)
  balance = round((total_deposits + total_withdrawals), 2)
  print(total_deposits)
  print(total_withdrawals)
  print(balance)

print_transactions(data)
print_summary(data)

print('Negative Indexing & Deletions')

"""Python allows us to use negative indexing to retrieve values from the end of an indexable object, such as a list
We can use any negative value up to and including the length of the list, which would retrieve the first value"""

scores = [4.5, 5, 3, 4, 3.5, 4, 6]
latest = scores[-1]
print(latest)   # 6
print(scores[-6])   # 5

scores[-3] = "Jill"   # We can also modify list items in the given position.
print(scores)         # [4.5, 5, 3, 4, 'Jill', 4, 6]
scores.remove('Jill')
print(scores)
scores.remove(4.5)
scores[3] = "Oleg"
print(scores)         # [5, 3, 4, 'Oleg', 6]
scores.remove('Oleg')

new_score = sorted(scores)
print(new_score)  # [3, 4, 5, 6]
ever_new_score = reversed(new_score)
print(ever_new_score)   # <list_reverseiterator object at 0x000001987EC077C0>
# reversed() returns an iterator object, not a list. This is more memory-efficient, but if you want to see the actual
# reversed list, you need to convert it or iterate through it.
print(list(ever_new_score)) # [6, 5, 4, 3]

"""Tuples are also ordered data structures and values can be retrieved, but they are immutable and so cannot be modified"""

info = ("Graz", "Austria", "Europe", "World")
print(info[-4])       # Graz
# info[-4] = "Russia"   - TypeError: 'tuple' object does not support item assignment because tuple is immutable
# print(info)

"""The del keyword allows us to delete objects, or items within a data structure
del can be used to delete any object, including data structures such as dictionaries, lists, and sets
"""
winners = ["John", "Helen", "Sigmund", "Olaf"]
del winners[-1]
print(winners)    # ['John', 'Helen', 'Sigmund']

# letters = {'a', 'b', 'c'}
# del letters
# print(letters)    # NameError: name 'letters' is not defined

product = {'category': 'book',
           'price': 4.99,
           'in_shop': True}

del product['in_shop']
print(product)      # {'category': 'book', 'price': 4.99}

winners[-1] = "Oleg"
product['price'] = 5
print(winners)  # ['John', 'Helen', 'Oleg']
print(product)  # {'category': 'book', 'price': 5}

print('Slice Notation')

"""Sometimes we want to retrieve multiple values from a list. We can do this using slicing. Let's look at the [start:stop] slicing syntax
The value to the left of the colon: is the start position for the slice. As we've covered previously, Python indexing starts at zero
The start value can be positive, negative, or omitted completely. Negative values mean 'start this many elements back from the end'
"""

ingredients = ["eggs", "flour", "sugar", "salt", "beetroot"]
print(ingredients[0:2])   # ['eggs', 'flour']

# consider [start stop] position
print(ingredients[4:])    # ['beetroot']
print(ingredients[1:])    # ['flour', 'sugar', 'salt', 'beetroot']
print(ingredients[:2])    # ['eggs', 'flour'] == print(ingredients[0:2])
print(ingredients[-2:])   # ['salt', 'beetroot'] - от -2 ("salt") - start и вправо до конца
print(ingredients[:-2])   # ['eggs', 'flour', 'sugar'] - от начала - start и до -2
print(ingredients[2:4])   # ['sugar', 'salt'] - от 2 ("sugar") и до 'salt' 4 не включая ("beetroot")

"""Specifying a range outside the length of a list as the starting index will return an empty list, rather than resulting in an error"""

letters = ["A", "B", "C", "D", "E"]
print(letters[6:])        # []

"""We can also use a format with two colons, [start:stop:step] , where step determines how Python steps between start and end"""
# [start:stop:step]

alphabet = ["A", "B", "C", "D", "E", "F"]
print(alphabet[1:6:2])    # ['B', 'D', 'F'] - start 1-"B" до 6-"F", step каждый второй
print(alphabet[::2])      # ['A', 'C', 'E'] - с первой и до конца каждую второе значение

"""Each value can be positive, negative, or omitted completely. To use the step value, we must always have two preceeding colons
step can be negative, which allows us to use a start value larger than the end value. The order of the elements is reversed
If no start or end value are given, Python will automatically work from the end of a list if a negative step is provided"""
print(alphabet[:3:2])     # ['A', 'C'] - с начала до 3го с шагом каждый второй
print(alphabet[2::-1])    # ['C', 'B', 'A'] - с 2го "C" до конца, но в обратном порядке
print(alphabet[3:0:-1])   # ["D", "C", "B"] - c 3го ("D") влево до 0го ["A" не включая в обратном порядке
print(alphabet[::-3])     # ["F", "C"]  - с конца с шагом 3, так как негатив step
print(alphabet[0:2:-1])   # [] - с нулевого (слева) и в обратном направлении на 2, но в обратном направлении 2 > 0
# Почему получается пустой список:
  # start = 0 (начинаем с индекса 0 - элемент 'a')
  # stop = 2 (должны остановиться перед индексом 2)
  # step = -1 (двигаемся в обратном направлении, справа налево)
  # Проблема: Чтобы двигаться в обратном направлении (step = -1), должны начинать с бóльшего индекса и идти к меньшему.
  # Но здесь start (0) меньше чем stop (2), и при этом мы пытаемся идти в обратном направлении.

ratings = [3, 4, 2, 5, 1, 5, 4, 5]
print(ratings[7:2:-2])    # [5, 5, 5]
print(ratings[-1:2:-2])   # [5, 5, 5]

scrambled = ["X", "y", "3", "o", "e", "l", "5", "l", "a", "e", "f", "H", "z"]

hello = scrambled[-2:2:-2]
print(hello)  #

print('TASK BANK TRANSACTIONS ANALYSIS')

data = [
  (749.17, "Investment Return"),
  (-11.54, "Utilities"),
  (-247.58, "Online Shopping"),
  (981.17, "Investment Return"),
  (-410.65, "Rent"),
  (310.60, "Rent"),
  (563.70, "Gift"),
  (220.79, "Salary"),
  (-49.85, "Car Maintenance"),
  (308.49, "Salary"),
  (-205.55, "Car Maintenance"),
  (870.64, "Salary"),
  (-881.51, "Utilities"),
  (518.14, "Salary"),
  (-264.66, "Groceries")
]

def print_transactions(transactions):
  for transaction in transactions:
    amount, statement = transaction
    print(f"${amount} - {statement}")

def print_summary(transactions):
  deposits = [transaction[0] for transaction in transactions if transaction[0] >= 0]
  withdrawals = [transaction[0] for transaction in transactions if transaction[0] < 0]
  total_deposited = sum(deposits)
  total_withdrawals = sum(withdrawals)
  balance = round(total_deposited + total_withdrawals, 2)
  print(total_deposited)
  print(total_withdrawals)
  print(balance)

def analyze_transactions(transactions):
  transactions_values = [transaction[0] for transaction in transactions]
  transactions_sorted = sorted(transactions_values)
  largest_withdrawal = min(transactions_sorted)
  largest_deposit = max(transactions_sorted)
  print(f'Largest withdrawal: {largest_withdrawal}')
  print(f'Largest deposit: { largest_deposit}')

def analyze_transactions_00(transactions):
  transactions_values = [transaction[0] for transaction in transactions]
  transactions_values.sort()
  largest_withdrawal = min(transactions_values)
  largest_deposit = max(transactions_values)
  deposits = [transaction for transaction in transactions_values if transaction >= 0]
  total_deposit = sum(deposits)
  try:
    average_deposit_value = round((total_deposit / len(deposits)), 2)
  except:
    average_deposit_value = 0
  print(f'Largest withdrawal: {largest_withdrawal}')
  print(f'Largest deposit: {largest_deposit}')
  print(average_deposit_value)


listik = []
for transaction in data:
  listik.append(transaction[0])
print(listik)

# listik = []
# for transaction in data:
#   value = transaction[0]
#   listik.append(value)
# print(listik)


while True:
  choice = input('Enter your option "print", "analyze", or "stop": ')
  if choice == "print":
    print_summary(data)
  elif choice == "analyze":
    analyze_transactions_00(data)
  elif choice == "stop":
    print('See you next time')
    break
  else:
    print("Invalid choice")






