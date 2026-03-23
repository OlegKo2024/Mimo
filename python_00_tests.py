# temperatures = [33, 16]
# if temperatures[2] > 45:        # there will be IndexError
#     raise ValueError("Something wrong") # Эта строка никогда не выполнится
# print('Temperature is ok"')

# temperatures = [33, 16]
# if temperatures[0] > 30:
#     raise ValueError("Too hot")
# print('Temperature is ok"')
"""
    raise ValueError("Too hot")
ValueError: Too hot
"""

# УЛУЧШАЕМ ПЕРЕХВАТЫВАЯ

temperatures = [33, 16]
try:
    if temperatures[0] > 30:
        raise ValueError("Too hot")
except ValueError as e:
    print(e)                            # Too hot
print('Otherwise temperature is ok"')   # Otherwise temperature is ok"


def calculate_age(age):
    try:
        adult_years = age - 18
    except TypeError:  # except: перехватывает ЛЮБОЕ исключение
                        # если неправильно указать тип ошибки, например, ValueError, будет ошибка TypeError и остановка:
                        # TypeError: unsupported operand type(s) for -: 'str' and 'int'
        print(f"Input {age} is not a number")
        return "Be careful" # Иначе будет None
    else:
        print('I am printed if successful')
    finally:
        print('I am printed in any case')
    return adult_years


print(calculate_age('hi'))  # Input hi is not a number / I am printed in any case / Be careful
print(calculate_age(150))   # I am printed if successful / I am printed in any case / 132


def calculate_age(age):
    try:
        # Проверка типа (TypeError)
        adult_years = age - 18

        # Проверка величины (ValueError)
        if age < 0:
            raise ValueError("Age cannot be negative")
        elif adult_years > 150:
            raise ValueError("Age is too large to be true")
        elif adult_years < 0:
            raise ValueError("Adult age can not be negative")

        return adult_years

    # except TypeError:
    #     # Обработка нечислового ввода -
    #     print(f"Input is not a number")
    #     return "No result (instead on None)"
    # except ValueError as e:
    #     # Обработка неподходящего значения - custom exception
    #     print(type(e).__name__, {e})    # ValueError {ValueError('Age is too large to be true')}
    #                                     # ValueError {ValueError('Adult age can not be negative')}
    #     return None
    except Exception as e:
        # Перехват любых других ошибок (на всякий случай)
        print(f"Unexpected error: {type(e).__name__} {e}")
        return None

# Result if Exception as e: if left:
# Unexpected error: TypeError unsupported operand type(s) for -: 'str' and 'int'
# None
# Unexpected error: ValueError Age is too large to be true
# None
# Unexpected error: ValueError Adult age can not be negative
# None

print(calculate_age("hi"))  # Input is not a number / No result (instead on None)
print(calculate_age(200))  # ValueError: Age is too large to be true, None
print(calculate_age(10))  # Value error: Age is too small, None
print(calculate_age(100))  # 82
print(calculate_age(25))  # 7


def calculate_age(age):
    try:
        # Проверка типа (TypeError)
        if not isinstance(age, (int, float)):
            raise TypeError("Input must be a number")

        adult_years = age - 18

    except TypeError:
        print("Input is not a number")
        return None

    else:
        # Этот блок выполняется ТОЛЬКО если в try не было исключений
        try:
            # Проверка величины (ValueError)
            if adult_years > 150:
                raise ValueError("Age is too large")
            if adult_years < 0:
                raise ValueError("Age is too small")

            return adult_years

        except ValueError as e:
            print(f"Value error: {e}")
            return None

    finally:
        # Этот блок выполняется ВСЕГДА, независимо от исключений
        print(f"Function completed for age: {age}")


# Тестирование
print("=== Test 1 ===")
print(calculate_age("hi"))
print("\n=== Test 2 ===")
print(calculate_age(200))
print("\n=== Test 3 ===")
print(calculate_age(25))

def calculate_age(age):
    try:
        adult_years = age - 18
    except TypeError as e:
        print(type(e).__name__, e)    # TypeError unsupported operand type(s) for -: 'str' and 'int'
        return "Enter a number"

    else:
        try:
            if adult_years > 150:
                raise ValueError("Age is too large")
            if adult_years < 0:
                raise ValueError("Age is too small")
            return adult_years

        except Exception as e:
            # Перехват любых других ошибок (на всякий случай)
            print(f"Unexpected error: {type(e).__name__} {e}")
            return None

    finally:
    # Этот блок выполняется ВСЕГДА, независимо от исключений
        print(f"Function completed for age: {age}")


print(calculate_age("hi"))  # TypeError unsupported operand type(s) for -: 'str' and 'int' / Function completed for age: hi / Enter a number
print(calculate_age(200))   # Unexpected error: ValueError Age is too large / Function completed for age: 200 / None
print(calculate_age(10))    # Unexpected error: ValueError Age is too small / Function completed for age: 10 / None
print(calculate_age(25))    # Function completed for age: 25 / 7

list_age = ["hey", 300, 5, 20]
for item in list_age:
    print(calculate_age(item))


# try:
#     10 + score
# except NameError:
#     # Преобразуем NameError в более специфичную ошибку
#     raise ValueError("Score must be a number") from None  # c from None печатаем только
# Получим:
    # ValueError: Score must be a number

# try:
#     10 + score
# except NameError as e:
#     # Преобразуем NameError в более специфичную ошибку
#     # Сохраняем оригинальную ошибку или создаем уточненную
#     raise ValueError("Invalid number") from e     # без from None сохраняем цепочку сообщений
# Получим:
    # NameError: name 'score' is not defined
        # The above exception was the direct cause of the following exception:
    # ValueError: Invalid number

# try:
#     10 + score      # ← Здесь возникает NameError (score не определен)
# except NameError as e:  # # ← Но вы ловите только TypeError - уже поменял! и тогда # нижний блок НИКОГДА не выполнится для NameError
#     # Сохраняем оригинальную ошибку или создаем уточненную
#     raise ValueError(f"Invalid score: {score}") from e

# Получаем:
    # NameError: name 'score' is not defined
        # During handling of the above exception, another exception occurred:
    # NameError: name 'score' is not defined

# Повторение, так как используем {score} ← ОШИБКА ЗДЕСЬ!
#     # Мы пытаемся использовать score, который не существует! - так что лучше без него.

score = 5 # 'a'
try:
    result = 10 + score
except Exception as e:
    if isinstance(e, NameError):
        raise ValueError(f"Variable 'score' is not defined") from e
    elif isinstance(e, TypeError):
        raise ValueError(f"Invalid score type") from e
    else:
        raise  # Пробрасываем другие исключения как есть
else:
  print(result) # 15

""" Ваши правила (правильные):
✅ Указывать правильный тип ошибки - иначе блок except не сработает

✅ from e - сохраняет цепочку исключений для отладки

✅ from None - скрывает оригинальную ошибку, показывая только конечную

✅ Можно указывать несколько типов ошибок - преобразуются в указанную конечную"""

entry = 50 # "50"
try:
    result = entry * 1.5
except:
    raise ValueError("result cannot be calculated")
else:
    print(result)     # 75.0
finally:
    print("Try another value?") # Try another value?

# TypeError: can't multiply sequence by non-int of type 'float'
    # During handling of the above exception, another exception occurred:
# ValueError: result cannot be calculated

score_a = 5
score_b = '3'

try:
    multiplier = score_a / score_b

except:
    multiplier = "Cannot be calculated"

finally:
    print(multiplier)   # Cannot be calculated

tasks = ["email boss", "fix bug", "attend meeting"]

for task in tasks:
  if task == "fix bug":
    print("Urgent task found: fix bug")
    continue                            # не выполняю итерацию до конца - не иду print(f"Working on: {task}"), а иду на следующую итерацию
  print(f"Working on: {task}")

# Working on: email boss
# Urgent task found: fix bug
# Working on: attend meeting