import random

suits = ["♥", "♦", "♣", "♠"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "12", "14", "16", "20"]


def create(suits, ranks):
    deck = []
    for i in suits:
        for j in ranks:
            deck.append((i, j)) # Add a tuple (suit, rank) to deck
    random.shuffle(deck)        # переназначить не могу, та как random.shuffle() изменяет список на месте (in-place) и возвращает None, а не новый перетасованный список.
    print(deck)
    return deck

def draw(deck, num):
    your_draw = []
    for _ in range(num):
        your_draw.append(deck.pop())
    com_draw = []
    for _ in range(num):
        com_draw.append(deck.pop())
    return your_draw, com_draw, deck

def score(your_draw, com_draw):
    your_score = 0
    com_score = 0
    for i in your_draw:
        your_score += int(i[1])     # вытаскиваем второе значение из tuple, преобразуем строку в число
    for j in com_draw:
        com_score += int(j[1])      # вытаскиваем второе значение из tuple, преобразуем строку в число
    return your_score, com_score

def wins(your_score, com_score, your_wins, com_wins):    # добавили your_wins, com_wins
    # your_wins = 0
    # com_wins = 0
    if your_score > com_score:
        your_wins += 1
    elif your_score == com_score:
        your_wins += 0.5
        com_wins += 0.5
    else:
        com_wins += 1
    return your_wins, com_wins

def game():
    deck = create(suits, ranks)
    your_wins = 0               # добавили
    com_wins = 0                # добавили

    while len(deck) > 0:
        num = int(input('How many to draw: '))
        if num > len(deck) / 2:
            print(f'There are {len(deck) / 2} cards in the deck to draw')
            continue
        else:
            your_draw, com_draw, deck = draw(deck, num)
            print(your_draw)
            print(com_draw)
        your_score, com_score = score(your_draw, com_draw)
        your_wins, com_wins = wins(your_score, com_score, your_wins, com_wins)  # добавили your_wins, com_wins

        print(f"Your score: {your_score}, Computer score: {com_score}")
        print(f"Current wins - You: {your_wins}, Computer: {com_wins}")

    return f"Game is over! {'You won!' if your_wins > com_wins else 'Draw!' if your_wins == com_wins else 'Com won!'}"


# if __name__ == '__main__':
#     print(game())


def age_if_raise(age):
    if not 18 <= age < 150:
        raise ValueError(f"Age {age} is not confirmed") # we raise an error if age is not within the range
                                                        # перехвата нет
    else:
        print(f"Age {age} confirmed")

def age_try_if_raise_except(age):
    try:
        if not 18 <= age < 150:
            raise ValueError(f"Age {age} is not confirmed")
        else:
            print(f"Age {age} confirmed")
    except ValueError as e:                             # есть перехват
        print(f"Error: {e}")                            # Error: Age 17 is not confirmed


def age_try_if_many_raise_except(age):
    try:
        if not age >= 18:
            raise ValueError(f"Age {age} is too small")
        elif not age < 150:
            raise ValueError(f"Age {age} is too big")
        else:
            print(f"Age {age} confirmed")
    except ValueError as e:                             # есть перехват
        print(f"Error: {e}")                            # Error: Age 17 is too small
                                                        # Error: Age 170 is too big

def age_check(age):
    try:
        if not age >= 18:
            raise ValueError(f"Age {age} is too small")
        elif not age < 150:
            raise ValueError(f"Age {age} is too big")
        else:
            print(f"Age {age} confirmed")
    except ValueError as e:                             # есть перехват
        print(f"Error: {e}")                            # Error: Age 17 is too small
                                                        # Error: Age 170 is too big
    finally:
        print('Party must go on')                       # Party must go on

def age_check_correct(age):
    try:
        if not age >= 18:
            raise ValueError(f"Age {age} is too small")
        elif not age < 150:
            raise ValueError(f"Age {age} is too big")
    except ValueError as e:                             # есть перехват
        print(f"Error: {e}")                            # Error: Age 170 is too big
    else:                                               # Блок else выполняется только если не было исключения в блоке try.
        print(f"Age {age} confirmed")
    finally:
        print('Party must go on')                       # Party must go on

if __name__ == '__main__':
    age_if_raise(18)
    age_try_if_raise_except(17)
    age_try_if_many_raise_except(17)
    age_try_if_many_raise_except(170)
    age_check(170)
    age_check_correct(170)

# Блок else выполняется только если не было исключения в блоке try. Это полезно, когда:
    # Нужно разделить код, который может вызвать исключение, от кода, который его не вызовет
    # Важно избежать случайного перехвата исключений из кода, который не должен обрабатываться в except

# Используйте простой except если вам достаточно своего сообщения
    # except FileNotFoundError:
#       print(f"Файл {filename} не найден")  # Свое сообщение
# Используйте except ... as e если вам нужно системное сообщение или атрибуты исключения
    # except FileNotFoundError as e:
#     print(f"Ошибка при открытии файла: {e}")
#     # e содержит: [Errno 2] No such file or directory: 'file.txt'

def divide_numbers(a, b):
    try:
        print("1. Пытаемся выполнить деление")
        result = a / b
    except ZeroDivisionError:
        print("2. Поймали исключение: деление на ноль!")
        return None
    except TypeError:
        print("2. Поймали исключение: неверный тип данных!")
        return None
    else:
        print("3. Всё хорошо, исключений не было")
        print(f"   Результат: {result}")
        return result
    finally:
        print("4. Это выполняется ВСЕГДА!")
        print("-" * 30)

# Тестируем:
print("Случай 1: Нормальное деление")
divide_numbers(10, 2)

print("\nСлучай 2: Деление на ноль")
divide_numbers(10, 0)

print("\nСлучай 3: Неверный тип")
divide_numbers("10", 2)


print('Перехват разных типов ошибок')

def divide_numbers_ex(a, b):
    try:
        print("Пытаемся выполнить деление")
        result = a / b
    except Exception as e:
        print(f'Поймали исключение {type(e).__name__}: {e}')
        return None
    else:
        print("Всё хорошо, исключений не было")
        print(f"   Результат: {result}")
        return result

print("Случай 1: Нормальное деление")
divide_numbers_ex(10, 2)

print("\nСлучай 2: Деление на ноль")
divide_numbers_ex(10, 0)    # Даст: Поймали исключение ZeroDivisionError: division by zero

print("\nСлучай 3: Неверный тип")
divide_numbers_ex("10", 2)  # Даст: Поймали исключение TypeError: unsupported operand type(s) for /: 'str' and 'int'

print('Переназначение ошибки')

def restate_error(anyvalue, zero):
    try:
        result = anyvalue / zero
    except:
        raise ValueError("I want ValueError if zero")
    print(result)

    # ZeroDivisionError: division by zero
    # During handling of the above exception, another exception occurred:
    # ValueError: I want ValueError if zero
        # Почему останавливается:
        # Перехватили исходное исключение
        # Но создали НОВОЕ ValueError с помощью raise
        # Новое исключение НЕ ПЕРЕХВАЧЕНО - программа останавливается
        # Чтобы перехватить исключение, которое создается через raise внутри except, нужно использовать внешний try/except блок


if __name__ == '__main__':
    restate_error(10, 0)

