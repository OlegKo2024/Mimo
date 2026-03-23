scores = [0, 0, 0, True]
print(min(scores))
print(max(scores))

print(bool('one'))  # True
print(bool(1))      # True

print(bool(''))     # False
print(bool(0))      # False

food = ['pizza', 'pasta']
food.append('coffee')
print(food)  # ['pizza', 'pasta', 'coffee']

food = ['pizza', 'pasta']
food.extend(['burger', 'sushi'])
print(food)  # ['pizza', 'pasta', 'burger', 'sushi']

dataset_1 = [1, 2, 3]
dataset_2 = [4, 5]

combined = dataset_1 + dataset_2
combined.sort(reverse=True)                         # изменяет исходный список
print(combined)                                     # [5, 4, 3, 2, 1]

combined = dataset_1 + dataset_2
combined_sorted = sorted(combined, reverse=True)    # НЕ изменяет исходный список - имеем два списка
print(combined)                                     # [1, 2, 3, 4, 5]
print(combined_sorted)                              # [5, 4, 3, 2, 1]
"""
Метод	        Возвращает	    Изменяет исходный список
list.sort()	    None	        ✅ Да
sorted(list)	новый список	❌ Нет
"""

free_seats = [5, False, 5.1, 'string', 5]
print(free_seats.count(True))               # 0
print(free_seats.count(5))                  # 2

flavors = ["vanilla", "chocolate", "strawberry", "vanilla", "vanilla"]

print(flavors.count("vanilla"))

ingredients = ["flour", "butter", 2, "eggs"]

has_sugar = 3 in ingredients                # False
print(has_sugar)

todo_list = []

while True:
  if not todo_list:
    print("Your ToDo list is empty")
  else:
    index = 1
    for task in todo_list:
      print(f"{index}. {task}")
      index += 1
  print("Options:")
  print("1) Add Task")
  print("2) Remove Task")
  print("3) Quit")
  choice = input(f'Enter your option: ')
  if choice == "1":
    print("Adding task")
    new_task = input("Enter the task: ")
    todo_list.append(new_task)
    print(f'Task "{new_task}" added')
  elif choice == "2":
    if not todo_list:
      print("Your ToDo list is empty")
    else:
      todo_list.pop()
  elif choice == "3":
    print("Quitting")
    break
  else:
    print('No valid number')

"""
В Python пустые коллекции считаются False в булевом контексте:

python
# Все эти условия будут False если коллекция пустая:
if not []:          # True - список пустой
if not "":          # True - строка пустая  
if not {}:          # True - словарь пустой
if not set():       # True - множество пустое
if not ():          # True - кортеж пустой

# И True если не пустые:
if [1, 2]:          # True
if "hello":         # True
if {'a': 1}:        # True
"""

todo_list = []
print(bool(todo_list))

if not todo_list:
    print("Список пустой!")  # Выполнится

if todo_list: # Это оценивается как False
    print("Этот код не выполнится")  # Пропускается - не выполняется
else:
    print("Значит список пустой")


todo_list = ["task1", "task2"]

if not todo_list:
    print("Список пустой!")  # Не выполнится
else:
    print("В списке есть задачи!")  # Выполнится
