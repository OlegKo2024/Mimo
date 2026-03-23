italian_food = ["Pasta Bolognese", "Pepperoni pizza", "Margherita pizza", "Lasagna"]


def find_meal(name, menu):
    if name in menu:
        return name


def select_meal(name):
    return find_meal(name, italian_food)


def display_available_meals():
    print(f"Available Italian Meals:")
    for meal in italian_food:
        print(meal)

def display_available_meals_():
    return f"Available Italian Meals: {'! '.join(italian_food)}"    # Available Italian Meals: Pasta Bolognese! Pepperoni pizza! Margherita pizza! Lasagna
    # Joins all items in the list using ', '.join(italian_food) - this combines them with commas and spaces

def create_summary(name, amount):
    order = select_meal(name)
    if order:
        return f'{amount.capitalize()} of {order} confirmed'
    else:
        return 'Meal not found'


print('Welcome to the Food Order System!')
print(display_available_meals_())

name_input = input('What would you like to order: ')
amount_input = input(f'How many of {name_input} would you like to order: ')

result = create_summary(name_input, amount_input)
print(result)


user = "Amy"
def greet_user(name):
  greeting = "Hi"
  print(f"{greeting} {name}!")

print(f"Hi {user}!")
greet_user('Oleg')

shipping = 10

def calculate_total(cart):
    shipping = 20           # first local scope, if nothing than global scope
    print(cart + shipping)


calculate_total(54)


price = 100
discount = 10

for _ in range(3):
  price = price - discount

print(f"Discount: {discount}")
print(f"Price: {price}")            # Price: 70


def update_first_place(leaderboard, player):
    leaderboard[0] = player
    return leaderboard

leaderboard = ["Jay", "Meg", "Cy"]
leaderboard = update_first_place(leaderboard, "Lena")
print(leaderboard)

# replace() method on a list of sentences that need correction
sentences = [
    "I like cats,",
    "She has two cats,",
    "Cats are wonderful pets"
]

# Replace "cats" with "dogs" in each sentence
corrected_sentences = [sentence.replace("cats", "dogs") for sentence in sentences]
print(corrected_sentences)
# Output: ['I like dogs', 'She has two dogs', 'Dogs are wonderful pets']

# Or using a loop
corrected_sentences = []
for sentence in sentences:
    corrected_sentences.append(sentence.replace("cats", "dogs"))

print('Many replacements')
corrected_sentences = [sentence.replace("cats", "dogs").replace(",", "!") for sentence in sentences]
print(sentences)            # ['I like cats,', 'She has two cats,', 'Cats are wonderful pets']
print(corrected_sentences)  # ['I like dogs!', 'She has two dogs!', 'Cats are wonderful pets']


def display_specials(specials):
    print("Today's specials:")
    return specials

specials_list = ["pizza", "risotto"]
print(display_specials(specials_list))  # Today's specials: ['pizza', 'risotto']

def count_items(basket):
    print(basket.count("jeans"))

basket_items = ["t-shirt", "jeans", "sweater", "jeans"]
count_items(basket_items)


def onboard_passengers(bookings):
    counter = 1
    while counter <= bookings:
        print(f"Passenger {counter} on board")
        counter += 1

onboard_passengers(4)

def display_players(team):
    for number, name in enumerate(team, start=1):
        print(f"Player {number}: {name}")
        print(number, ":", " ", name, sep='')   # 1: Kim - sep='' - убираем везде, " ", - добавляем где надо.
        print(str(number) + ": " + name)    # Convert the integer to string

team_1 = ["Kim", "Lee"]
display_players(team_1)

email = "laurie@gmail.com"
user_and_domain = email.split("@")

print(user_and_domain)      # ['laurie', 'gmail.com']
print(user_and_domain[0])   # "laurie" (username)
print(user_and_domain[1])   # "gmail.com" (domain)

italian_food = ["Pasta Bolognese", "Pepperoni pizza", "Margherita pizza", "Lasagna"]
indian_food = ["Curry", "Chutney", "Samosa", "Naan"]


def find_meal(name, menu):
    if name in menu:
        return name


def select_meal(name, type_input):
    if type_input == "Italian":
        return find_meal(name, italian_food)
    elif type_input == "Indian":
        return find_meal(name, indian_food)
    else:
        None
def display_available_meals(type_input):
    if type_input == "Italian":
        print(f"Available Italian Meals:")
        for meal in italian_food:
            print(meal)
    elif type_input == "Indian":
        print(f"Available Indian Meals:")
        for meal in indian_food:
            print(meal)
    else:
        (f"{food_type} - invalid food type")

def create_summary(name, type_input, amount):
    order = select_meal(name, type_input)
    if order:
        return f'{amount.capitalize()} of {order} confirmed'
    else:
        return 'Meal not found'

print('Welcome to the Food Order System!')
food_type = False
while not food_type:                            # or while True, пока не True
    type_input = input('What type of food would you like: ')
    if type_input in ["Italian", "Indian"]:     # if type_input == "Italian" or type_input == "Indian":
        food_type = True                        # or break
    else:
        print('Такого типа меню нет')
display_available_meals(type_input)

name_input = input(f'What of {type_input} food would you like to order: ')
amount_input = input(f'How many of {name_input} would you like to order: ')

result = create_summary(name_input, type_input, amount_input)
print(result)

