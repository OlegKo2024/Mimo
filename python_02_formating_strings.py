is_close = True
is_far = not is_close
print(is_far)   # False

print(f"{2} new messages")  # 2 new messages
# we add the different kind of value in curly braces, so it'll display as one print statement. Like here, with {2}

print(f"2 new messages")    # 2 new messages

print(f"'2' new messages")  # '2' new messages

new_messages = 2
print(f"{new_messages} new messages")   # variable

new = 5
read = 2
print(f"{new - read} unread messages")  # 3 unread messages

print(f"{5} new messages and {2} friend requests")  # 5 new messages and 2 friend requests

new = 5
status = f"{new} new messages"
print(status)   # 5 new messages

print(bool(2)) # True
print(bool("Oleg")) # True
print(bool(0))  # False
print(bool(''))  # False

# one = input("Enter 0: ")
# one = int(one)
# print(type(one))

missing_input = "address"                 # This assigns the string "address" to the variable missing_input
no_address = missing_input == "address"   # Compares the current value of missing_input with the string "address" (using ==)
                                          # Assigns the result of that comparison (which is a boolean: True or False) to no_address

print(missing_input)  # address
print(no_address)     # True

if no_address:        # if True
  print("Please fill in your shipping address")

missing_input = "address"
no_address = missing_input  # This just copies the string "address"

print(missing_input)  # address
print(no_address)     # address

if no_address:        # this is True just because if no_address = "address" (a non-empty string), not because missing_input == "address" as above
  print("Please fill in your shipping address")

print(missing_input)  # address
print(no_address)     # address

import random

# print("Let's play rock, paper, or scissors")
# player_choice = input('Choose rock, paper, or scissors: ').lower()
# choices = ["rock", "paper", "scissors"]
# computer_choice = random.choice(choices)
# print(f"Computer chose: {computer_choice}")
# if (player_choice == "rock" and computer_choice == "scissors") or (
#         player_choice == "scissors" and computer_choice == "paper") or (
#         player_choice == "paper" and computer_choice == "rock"):
#   winner = "Player"
# elif (player_choice == "rock" and computer_choice == "rock") or (
#         player_choice == "scissors" and computer_choice == "scissors") or (
#         player_choice == "paper" and computer_choice == "paper"):
#   winner = "Tie",
# else:
#   winner = "Computer"
# if winner == "Player":
#   print('You won')
# elif winner == "Computer":
#   print('Computer won')
# else:
#   print('It is a tie!')
"""
winner = "Player"
result = 'You won' if winner == "Player" else 'Try again!' # [значение_если_True] if [условие] else [значение_если_False]
print(result)

print("Let's play rock, paper, or scissors")
player_choice = input('Choose rock, paper, or scissors: ').lower()
choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)
print(f"Computer chose: {computer_choice}")
if (player_choice == "rock" and computer_choice == "scissors") or (
        player_choice == "scissors" and computer_choice == "paper") or (
        player_choice == "paper" and computer_choice == "rock"):
  winner = "Player"
elif (player_choice == "rock" and computer_choice == "rock") or (
        player_choice == "scissors" and computer_choice == "scissors") or (
        player_choice == "paper" and computer_choice == "paper"):
  winner = "Tie"
else:
  winner = "Computer"
print("You won" if winner == "Player" else "Try again")
"""

is_electric = True

while is_electric == True:
  print("Boogie woogie woogie")   # Boogie woogie woogie
  is_electric = False

print('new run')

is_electric = True

while is_electric:
  print("Boogie woogie woogie")   # Boogie woogie woogie
  is_electric = False

for i in range(1, 6):
  print(i)
else:
  print('Loop has ended')

for i in range(1, 6):
  print(i)
print('Loop has ended')


tasks = ["email boss", "fix bug", "attend meeting"]

print('continue')

for task in tasks:
  if task == "fix bug":
    print("Urgent task found: fix bug")
    continue                            # не выполняю итерацию до конца - не иду print(f"Working on: {task}"), а иду на следующую итерацию
    # ⭐ Skips the rest of this iteration
  print(f"Working on: {task}")          # Only runs if task != "fix bug"
  print("  ✓ Logging completed task")
  print("  ✓ Updating progress tracker")
  print("  ✓ Sending notification\n")

# Working on: email boss
#   ✓ Logging completed task
#   ✓ Updating progress tracker
#   ✓ Sending notification
#
# Urgent task found: fix bug
# Working on: attend meeting
#   ✓ Logging completed task
#   ✓ Updating progress tracker
#   ✓ Sending notification

print('else')

for task in tasks:
  if task == "fix bug":
    print("Urgent task found: fix bug")
  else:                                 # совпадение, НЕ иду на else: "Working on: {task}", иду на "  ✓ Logging..."
    # ⭐ Only runs if condition is False
    print(f"Working on: {task}")        # Also runs for all non-"fix bug" tasks
  print("  ✓ Logging completed task")
  print("  ✓ Updating progress tracker")
  print("  ✓ Sending notification\n")

# Результат:
  # Working on: email boss
  #   ✓ Logging completed task
  #   ✓ Updating progress tracker
  #   ✓ Sending notification
  #
  # Urgent task found: fix bug  <-- сообщили и продолжили работать дальше
  #   ✓ Logging completed task
  #   ✓ Updating progress tracker
  #   ✓ Sending notification
  #
  # Working on: attend meeting
  #   ✓ Logging completed task
  #   ✓ Updating progress tracker
  #   ✓ Sending notification

# continue: "Если нашли баг - сообщи и пропусти всё остальное в этой итерации" --> все коды ниже пропускаются - идем на новую итерацию
# else: "Если нашли баг - сообщи, иначе - работай с задачей"  --> все коды ниже не пропускаются, то есть сообщилт и пошли обрабатывать следующие строки

import random

print("Let's play rock, paper, or scissors")

player_wins = 0
computer_wins = 0
choices = ["rock", "paper", "scissors"]

while player_wins < 2 and computer_wins < 2:
  player_choice = input("\nChoose rock, paper, or scissors: ").lower()
  computer_choice = random.choice(choices)
  print(f"Computer chose: {computer_choice}")

  if (player_choice == "rock" and computer_choice == "scissors") or (player_choice == "scissors" and computer_choice == "paper") or (player_choice == "paper" and computer_choice == "rock"):
    winner = "Player"
  elif player_choice == computer_choice:
    winner = "Tie"
    print("It's a tie - continue playing")
  else:
    winner = "Computer"

  if winner == "Player":
    print("You won")
    player_wins += 1
  elif winner == "Computer":
    print("Computer won")
    computer_wins += 1
  else:
    print("It's a tie")
  print(f'Current Score - Player: {player_wins}, Computer: {computer_wins}')
else:
  print(f'The game is over: {"Player Won" if player_wins == 2 else 'Computer Won'}')

reviewed_movies = ["Withnail and I", "Mad Max"]
print(reviewed_movies)

list = ['stick', 20, 20.02, True]
list.append(False)    # Adds the element to the END of the list
list.insert(0,100)    # Adds the element at a SPECIFIC POSITION (index 0 = beginning)
list.extend([14, 15, 16])   # add elements from another list/iterable
list += [24, 25, 26]        # Concatenation (similar to extend)
list += (34, 35, 36)        # Concatenation but tulip - no problem
print(list)   # [100, 'stick', 20, 20.02, True, False, 14, 15, 16, 24, 25, 26, 34, 35, 36]

todo_list = ['prepare', 'execute']
count = True
while count:
  new_task = input("Enter the task: ")
  todo_list.append(new_task)
  print(f'Task "{new_task}" added')
  if not todo_list:                     # if len(todo_list) == 0:
    print("Your ToDo list is empty")
  else:
    index = 1
    for task in todo_list:
      print(f'{index}. {task}')
      index += 1
      if index > 5:
        count = False

scores = [3, 6, 5, True]
print(max(scores))      # 6, if string than TypeError: '>' not supported between instances of 'str' and 'int'

scores = [0, 0, 0, True]
print(min(scores))      # 0
print(max(scores))      # True