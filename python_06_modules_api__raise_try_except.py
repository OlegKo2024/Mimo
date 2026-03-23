"""
Classes are a way to organize data and functionality together.
Like this Car class that groups related car variables (attributes) and methods
"""
class Car:
  wheels = 4
  doors = 4

  def start_engine(self):
    print("Vroom!")

my_car = Car()
print(my_car.wheels)  # 4
my_car.start_engine() # Vroom!

"""
We can add more organization to our code with something called a module, like with the math module here.
Python has a lot of built-in modules. The math module provides data like pi and methods for different math operations"""

import math

print("The value of pi is")
print(math.pi)      # data provided - 3.141592653589793

"""
To use the module, we add its name, followed by the method or data we want. 
Here we'll add math.sqrt(16) to call the square root method."""

square = math.sqrt(16)      # method provided
print(square)               # 4

"""We can find out the functionality a module has by using the help() instruction with the name of the module 
between the parentheses"""

help(math)

# pow(x, y, /)
# Return x ** y (x to the power of y)

power = math.pow(2, 3)
print(power)        # 8.0

"""Символ / в сигнатуре функции math.pow(x, y, /) не является параметром, который нужно передавать. 
Это синтаксис означает, что все параметры, стоящие слева от косой черты, являются только позиционными (positional-only)

Что такое "только позиционные аргументы"?
Это значит, что вы не можете вызывать эти параметры по их имени (с помощью keyword arguments). Пример для math.pow:
Правильно (только позиционно):
  result = math.pow(2, 3) # x=2, y=3
  print(result) # Вывод: 8.0
Неправильно (с использованием имен):
  result = math.pow(x=2, y=3) # Вызовет TypeError"""

print("Rounded up to the nearest number")
rounded = math.ceil(22.7324)
print(rounded)          # 23

"""statistics is another built-in module. It helps out with statistic functions like the mean of a list here"""
import statistics

scores = [4, 4, 3, 6, 1, 2, 8, 4]
mean = statistics.mean(scores)
print(f"Mean score is {mean}")    # Mean score is 4

"""Sometimes we want to use just part of a module, and not the whole functionality
In that case, we can use the keyword from to extract only the functionality we care about, like: from math import pi
When we use from, we don't need to add the name of the module anymore. Here we use mean instead of statistics.mean"""

from math import pi
from statistics import median

print("Value of pi is:")
print(pi)   # 3.141592653589793
result = median(scores)
print(f"Median result is {result}")   # Median result is 4.0

""" We can modify the name of the module we're importing. Like here, where statistics is renamed to stats 
Giving a new name to a module we're importing is known as aliasing. It's used to make longer module names shorter"""
import statistics as stats

sales = [23, 43, 26, 26, 29, 18, 24]

median = stats.median(sales)
print(median)         # 26

"""To let our program wait, we need the sleep module from the time library"""

from time import sleep as slp

print("Next message is not shown immediately.")
slp_time = 3
slp(slp_time)
print(f"The message is shown after {slp_time} delay.")

print("Errors & Exceptions")

"""Sometimes Python is unable to understand our code. This results in something called a SyntaxError
Incorrect or missing indentation will result in an IndentationError, which is a specific type of SyntaxError
Sometimes Python understands our code, but cannot execute it: share = 100 / 0 - ZeroDivisionError: division by zero
Python will raise an exception when it cannot perform an operation, like here: share = size / 6: NameError: name "size" is not defined
The text shown in the console when an exception is raised is called the traceback. It helps us debug our code, which means finding errors.
ZeroDivisionError, NameError and TypeError are examples of different types of exceptions.
details = {"name": "Pablo", "age": 27} details["email"] - KeyError: "email"
with open("myfile.txt"):  print(file) - FileNotFoundError
"3" + 1 - TypeError: must be str, not int
Objects may not have attributes or methods that we think they have, like using a mean function that does not exist:
scores = [25, 70, 45] 
scores.mean() - AttributeError: "list" object has no attribute "mean"
If an index is out of range, an IndexError exception will be raised: scores = [25, 50, 10] scores[5]
The traceback is best read from bottom to top, to understand what went wrong with our code.
"""
total = sum([7, 8, 6])  # 21
print(total)

list = [7, 8, 6]
total = sum(list)
print(total)            # 21

# Count occurrences of an element in a list
fruits = ['apple', 'banana', 'orange', 'apple', 'grape', 'apple']
apple_count = fruits.count('apple')
print(apple_count)  # Output: 3

# Count numbers
numbers = [1, 2, 3, 4, 2, 2, 5, 2]
two_count = numbers.count(2)
print(two_count)  # Output: 4

# Count character occurrences in a string
text = "hello world"
l_count = text.count('l')
print(l_count)  # Output: 3

# Count substring occurrences
sentence = "The cat chased the other cat"
cat_count = sentence.count('cat')
print(cat_count)  # Output: 2

# Count in tuples
colors = ('red', 'blue', 'green', 'red', 'yellow')
red_count = colors.count('red')
print(red_count)  # Output: 2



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

def draw_card(deck, cards_to_draw):
  cards_drawn = []
  for _ in range(cards_to_draw):
    cards_drawn.append(deck.pop())
  return cards_drawn, deck


deck = create_deck()
print(deck)     # [('♥', '2'), ('♣', '4'), ('♣', '9'), ('♣', 'J'), ('♠', '8'), ('♥', '5'), ('♦', 'J'), ('♣', '8'),...]
print(len(deck))    # 52

# Fixed Code:
# while len(deck) > 0:
#     try:  # Если fails, тогда идет на except
#         num_cards = int(input('How many cards do you want to draw: '))
#
#           # Check if requested cards exceed deck size
#         if num_cards > len(deck):
#             print(f'There are only {len(deck)} cards in the deck')
#             continue  # Go back to the start of the loop
#
#           # If validation passes, draw cards
#         cards_drawn, deck = draw_card(deck, num_cards)
#         print(cards_drawn[0:])
#
#     except ValueError:
#         print('Please enter a valid number')
#         continue  # Go back to the start of the loop
# print('We are out of cards')

# Alternative approach with custom exception:
# while len(deck) > 0:
#     try:
#         user_input = input('How many cards do you want to draw: ')
#         num_cards = int(user_input)
#     except ValueError as ve:
#         print(f'Enter a valid number: {ve}')              # работает независимо от нижнего except
#           # print(f'Enter a valid number: {ve}')          f-строки (рабочий вариант)
#           # print('Enter a valid number: ' + str(ve))     Конкатенация строк
#           # print('Enter a valid number:', ve)            Передача нескольких аргументов в print()
#           # Нельзя:   print('Enter a valid number: ' + ve)
#               # Python пытается выполнить это ДО вызова print
#               # result = 'Enter a valid number: ' + ve
#               # ↑ ОШИБКА на этом этапе! ValueError нельзя сложить со строкой
#               print(result)  # этот код даже не выполняется
#           # Функция print() сама по себе очень "умная" и работает с любыми типами (например, print(e)  # Python передает объект e в функцию print - работает)
#           но оператор + между строкой и не-строкой требует явного преобразования типов
#         continue
#     try:
#         if num_cards > len(deck):
#             raise ValueError(f'Cannot draw {num_cards} cards from deck of {len(deck)}')   # raise ValueError(...) - создает объект исключения с сообщением
#         cards_drawn, deck = draw_card(deck, num_cards)
#         print(cards_drawn[0:])
#     except ValueError as e:                                                     # except ValueError as e: - перехватывает это исключение
#         print(e)                                                                # print(e) - выводит сообщение об ошибке: Cannot draw 53 cards from deck of 52
#         continue                                                                # continue - переходит к следующей итерации цикла
# print('We are out of cards')

print("Playing with cards")

while len(deck) > 0:
    # Первый try/except для преобразования в int
    # Способ 1: Прямой перехват (для встроенных исключений)
    try:
        num_cards = int(input('How many cards do you want to draw: '))
    except ValueError:
        print('Please enter a valid integer')
        continue

    # Второй try/except для проверки количества карт
    # Способ 2: Создание и перехват (для кастомной логики)
    try:
        if num_cards <= 0:
            raise ValueError('Please enter a positive integer')
        if num_cards > len(deck):
            raise ValueError(f'Cannot draw {num_cards} cards from deck of {len(deck)}')

        cards_drawn, deck = draw_card(deck, num_cards)
        print(cards_drawn[0:])

    except ValueError as e:
        print(e)
        continue
print('We are out of cards')

"""
Поток выполнения второго try/except:
Проверяются условия в try
Если условие нарушено - бросается исключение
Исключение перехватывается в except
Печатается сообщение об ошибке
continue переходит к следующей итерации цикла"""

"""Sometimes we want to raise an exception when a condition we have defined is not met
To raise an exception we can define both the kind of error, and the error message, like
with ValueError. We can use exceptions to highlight when something cannot be working as it should be.
We can use conditions to validate inputs, and raise an exception when the conditions are not met."""

# age = -3
# if not age >= 0:
#   raise ValueError("age cannot be negative")
#
# scores = [125, 60, 189, 88, 16]
# if min(scores) < 0 or max(scores) > 180:
#   raise ValueError("Error in scores")
#
# temperatures = [33, 16, 23, 18]
# if temperatures[6] > 45:          # IndexError: list index out of range
#   raise ValueError                # Эта строка никогда не выполнится

# def calculate_age(age):
#     try:
#         adult_years = age - 18
#     except:                                                   # except: перехватывает ЛЮБОЕ исключение
#         raise TypeError("Input is not a number") from None    # ПЕРЕСОЗДАНИЕ исключения: raise TypeError(...) создает НОВОЕ исключение с другим типом и сообщением
#                                                               # например, если была ЛЮБАЯ ошибка (например, age = "hello")
#                                                               # Результат: Исходная ошибка заменяется на TypeError: Input is not a number
#                                                               # Без except/raise было бы: TypeError: unsupported operand type(s) for -: 'str' and 'int'
#     else:
#         if adult_years > 150:
#             raise ValueError("Age is too large")
#
# print(calculate_age("hello"))  # Остановится и выведет: "Input is not a number"

# Почему останавливается:
# Перехватили исходное исключение
# Но создали НОВОЕ TypeError с помощью raise
# Новое исключение НЕ ПЕРЕХВАЧЕНО - программа останавливается
# Чтобы перехватить исключение, которое создается через raise внутри except, нужно использовать внешний try/except блок:
# try:
#     try:
#         adult_years = age - 18
#     except:  # ← Перехватываем исходное исключение
#         raise TypeError("Input is not a number") from None  # ← Создаем новое
# except TypeError as e:  # ← Перехватываем НОВОЕ исключение
#     print(f"Перехвачено: {e}")  # ← Обрабатываем его
#     # Можно продолжить выполнение

def calculate_age_(age):
    try:
        adult_years = age - 18
    except TypeError:
        print("Input is not a number")  # Просто выводим сообщение
        return None  # продолжаем работу
    else:       # не работает
        try:
            if adult_years < 0:
                raise ValueError("Age is too small")
            if adult_years > 132:
                raise ValueError("Age is too large")
        except ValueError as error:
            print(error)
    return adult_years

# Тестируем:
print(calculate_age_("hello"))  # Выведет: Input is not a number и вернет None
print(calculate_age_(152))      # Выведет: Age is too large и вернет 134
print(calculate_age_(15))       # Выведет: Age is too small и вернет -3

# try:
#     # Код, который может вызвать исключение
# except SomeException:
#     # Код, который выполняется при возникновении исключения
# else:
#     # Код, который выполняется, если НЕ было исключения в try
# finally:
#     # Код, который выполняется ВСЕГДА (и при исключении, и без него)

# Блок else в try-except нужен, когда вы хотите отделить код, который может вызвать исключения (в try), от кода,
# который использует результаты успешного выполнения (в else), но при этом не хотите, чтобы исключения из второй части
# случайно перехватывались теми же except блоками.


print("Программа работает")

# Способ 0: Перехватываем все ошибки - плохой
try:
    login(user)
except:         # ПЛОХО (без типа ошибки) - перехватывает ВСЕ ошибки - Маскировка непредвиденных ошибок
                # Перехватывает KeyboardInterrupt, MemoryError, SystemExit и ВСЕ остальное!
  print("User not known, please try again")     # User not known, please try again

# Способ 1: Перехват без сохранением ошибки в переменную, но перехватываем только ожидаемые ошибки - средний
try:
  login(user)
except NameError:   # ХОРОШО - перехватывает только ожидаемые ошибки
  print("User not known, please try again")     # User not known, please try again
# НО без сохранением ошибки в переменной мы не можем:
# Узнать стандартное сообщение об ошибке
# Получить детальную информацию об исключении
# Логировать полную информацию для отладки кода

# Способ 2: Перехват с сохранением ошибки в переменную - лучший
try:
    login(user)
except NameError as e:
    print(f"NameError: {e}")                    # NameError: name 'login' is not defined
    print(e)                                    # name 'login' is not defined
    print("User not known, please try again")   # User not known, please try again

# Способ 3: Перехват всех исключений
try:
    login(user)
except Exception as e:
    print(f"Error type: {type(e).__name__}")    # Error type: NameError
    print(f"Error message: {e}")                # Error message: name 'login' is not defined
    print("User not known, please try again")   # ser not known, please try again

print('Детальный перехват с разными типами ошибок')

try:
    login(user)
except NameError as e:
    print(f"NameError: {e} - User not known, please try again") # NameError: name 'login' is not defined - User not known, please try again
try:
    10 + '10'
except TypeError as e:
    print(f"ValueError: {e} - Invalid user data")               # ValueError: unsupported operand type(s) for +: 'int' and 'str' - Invalid user data
try:
    10 / 0
except Exception as e:
    print(f"Unexpected error ({type(e).__name__}): {e}")        # Unexpected error (ZeroDivisionError): division by zero

"""try and except blocks tend to be used where we know there is a chance of the operation not being possible"""
hours = [10, 2]

try:
    average = sum(hours) / len(hours)
except:
    average = 0
print(average)          # 0 - правильный отступ - под ошибкой - Выполняется только при ошибке
                        # если без отступа, то будет выполняться всегда, то есть если [] - 0, то есть если [10, 2] - 6

try:
    average = sum(hours) / len(hours)
except ZeroDivisionError as zde:
    print(f'Error type / Error description: {type(zde).__name__} / {zde}')  # Error type / Error description: ZeroDivisionError / division by zero
    average = 0
print(average)

""" try: and except: are followed by an indented block of code. We can use pass if we want nothing to be executed after except:"""
try:
    print("Hello, " + user)
except:
    pass

"""The raise keyword is used along with a valid type of error and an optional message. It is usually used within an except code block."""
# try:
#   10 + score
# except:
#   raise ValueError("Invalid score")

"""Traceback (most recent call last):
  File "D:\PythonProjectUni\MimoProjects\python_modules_api.py", line 360, in <module>
    10 + score
         ^^^^^
NameError: name 'score' is not defined. Did you mean: 'scores'?

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "D:\PythonProjectUni\MimoProjects\python_modules_api.py", line 362, in <module>
    raise ValueError("Invalid score")
ValueError: Invalid score
"""

"""We can use an else statement at the end if we want to execute some code only when no error has been raised."""

details = {"name": "Helena",
           "occupation": "carpenter",
           "age": 35}

try:
    age = details["age"]
except:
    raise NameError("No age value in record")
else:
    print(f"Maximum heart rate is {220 - age}")    # Maximum heart rate is 185 - ELSE is used if no error is raised


""" We can use a finally statement at the end if we want to execute some related code regardless of whether an error was raised."""
entry = 50

try:
 result = entry * 1.5
except:
 raise ValueError("result cannot be calculated")
else:
  print(result)     # 75.0
finally:
  print("Try another value?")   # Try another value?

""" if entry = "50" we will get:
Try another value? - finally will work
    &
Traceback (most recent call last):
  File "D:\PythonProjectUni\MimoProjects\python_modules_api.py", line 396, in <module>
    result = entry * 1.5
             ~~~~~~^~~~~
TypeError: can't multiply sequence by non-int of type 'float'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "D:\PythonProjectUni\MimoProjects\python_modules_api.py", line 398, in <module>
    raise ValueError("result cannot be calculated")
ValueError: result cannot be calculated
"""

score_a = 5
score_b = '3'

try:
    multiplier = score_a / score_b

except:
    multiplier = "Cannot be calculated"

finally:
    print(multiplier)   # Cannot be calculated

score_a = 5
score_b = '3'

try:
    multiplier = score_a / score_b

except Exception as e:
    print(f'Type {type(e).__name__}: {e}')  # Type TypeError: unsupported operand type(s) for /: 'int' and 'str'
    multiplier = "Cannot be calculated"

finally:
    print(multiplier)   # Cannot be calculated