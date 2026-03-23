"""Object-Oriented Programming"""

"""As we build programs, we'll often need to create many similar but distinct objects
Creating new variables for each of the different configurations of a computer would take a lot of time and mistakes

To help to group data and functionality, we create a class. A class is a template that we use to create many similar but distinct things
By using a template, we can create different configurations without having to create individual variables like size and storage each time
"""


class Computer:

    def __init__(self, size, storage):
        self.size = size
        self.storage = storage

    def print_specs(self):
        print("Display size: " + self.size)
        print("Storage size: " + self.storage)


low_spec = Computer("13", "256GB")
high_spec = Computer("27", "1TB")

print("Low Spec Computer:")
low_spec.print_specs()

print("High Spec Computer:")
high_spec.print_specs()

class Flower:
    color = 'red'
    family = 'Rosaceae'

flower = Flower()
print(flower.color)     # red
print(flower.family)    # Rosaceae


class Flower:
    color = 'red'  # атрибут класса - Class attribute (shared by all instances)

    def __init__(self, name, height):
        self.name = name  # атрибут экземпляра - Instance attributes (unique to each instance)
        self.height = height  # атрибут экземпляра
        # Instance attributes belong to each specific object and can have different values for different instances

    def show_color(self):
        print(f"Цвет: {self.color}")  # Так можно!
        print(f"Цвет через класс: {Flower.color}")

f = Flower('rose', 2)               # Creating instance
print(f.name, f.height, f.color, Flower.color)  # rose 2 red red

fl = Flower('rose', 30)
print(fl.color)         # red
Flower.color = "blue"
fl.show_color()         # Цвет: blue
                        # Цвет через класс: blue

print('Атрибуты класса vs атрибуты экземпляра')
"""1. Атрибуты класса (то, что под class)
class Flower:
    color = 'red'           # атрибут класса
    family = 'Rosaceae'     # атрибут класса
Особенности:
Общие для всех объектов этого класса
Изменение влияет на все экземпляры
Хранятся в памяти один раз

2. Атрибуты экземпляра (в __init__)
class Flower:
    color = 'red'               # атрибут класса
    
    def __init__(self, name, height):
        self.name = name        # атрибут экземпляра
        self.height = height    # атрибут экземпляра
Особенности:
Индивидуальны для каждого объекта
Создаются при создании каждого объекта
Хранятся отдельно для каждого экземпляра

Пример: 
    (self.specific_color = specific_color)
    self.color = specific_color), как это можно использовать, когда color = 'unknown'
    """
class Employee:
    # Атрибуты класса - общие настройки
    company = "TechCorp"
    default_department = "Unassigned"
    default_status = "active"  # статус по умолчанию

    def __init__(self, name, specific_department=None, specific_status=None):
        self.name = name
        # Используем specific_department если передан, иначе берем default_department
        self.specific_department = specific_department  # Создается атрибут экземпляра self.specific_department со значением None
        self.department = specific_department if specific_department else Employee.default_department   # Тернарный оператор - проверка условия:
                                                                            # if specific_department → if None → False
                                                                            # Поскольку условие ложно, выбирается self.default_status
                                                                            # self.default_status ищется сначала в атрибутах экземпляра (не найден),
                                                                            # затем в атрибутах класса → находится Employee.default_department = "Unassigned"
        # Аналогично для статуса
        self.specific_status = specific_status
        self.status = specific_status if specific_status else self.default_status

    def display_info(self):
        print(f"{self.name} работает в {self.company}, отдел: {self.department}, статус: {self.status}")

# Создаем сотрудников
employee1 = Employee("Анна", "IT", "remote")
employee3 = Employee("Мария", "HR") # статус по умолчанию
employee2 = Employee("Иван")  # отдел и статус по умолчанию

print("=== Информация о сотрудниках ===")
employee1.display_info()  # Анна работает в TechCorp, отдел: IT, статус: remote
employee3.display_info()  # Мария работает в TechCorp, отдел: HR, статус: active
employee2.display_info()  # Иван работает в TechCorp, отдел: Unassigned, статус: active


"""When we want to use our class template to create something, we start by creating a variable, like fluffy here
Next, we add the class name and parentheses to create it, like with Virtual_Pet() here
When we create variables from the class template, we're creating instances. 
fluffy and benny are instances of the VirtualPet class."""

"""The VirtualPet class we're using to create the fluffy variables is called the definition. 
VirtualPet is the definition, fluffy is an instance"""
class VirtualPet:   # definition
  color = "brown"

fluffy = VirtualPet()   # instance = definition - we start by creating a variable, like fluffy here
benny = VirtualPet()
print(fluffy)           # <__main__.VirtualPet object at 0x000001D72A82EF90>

"""To access a class variable, we add the instance name, a ., and the name of the variable we want"""
print(fluffy.color)     # brown


"""Classes can have functions too, which are known as methods when they're inside of a class. Like the bark() method here
self is a special keyword that we need to use inside our class definition. We pass self as the first parameter to all the methods we add
We use self as a parameter in the class methods so that we can access the class variables like color inside the methods
Inside display_color(), self.color is how we access the value of the class variable color = "brown"
Without using self we wouldn't be able to access the class variables 
as they are declared outside of the class method's scope
"""
class Virtual_Pet:
    color = "brown"

    def bark(self):     # We use self as a parameter in the class methods so that we can access the class variables
        print("Bark")

    def display_color(self):    # we can access the class variables
        print(self.color)       # brown - we access the value of the class variable color

rocky = Virtual_Pet()
print(rocky.color)      # brown
# To use a class method, it's the same as using a class variable, except we need to add parentheses
rocky.bark()
rocky.display_color()   # brown

class Pokemon:
    name = "pikachu"

    def introduce(self, age):   # приходит число, надо перевести в строку или передать как строку: actor.introduce("21")
        print("Hi!")
        print("I am " + self.name + " " + str(age) + ' years old')  # или использовать f-строку
        print(f"I am {self.name} {age} years old")  # или использовать f-строку

actor = Pokemon()

actor.introduce(21)

print("self and cls")

"""Когда использовать cls:"""

class Pet:
    default_color = "class_color"
    gen_location = "class_location"
    pets_created = 0                    # счетчик всех созданных питомцев

    def __init__(self, family, subfamily, name, color='ins_color', spec_location=None):
        self.family = family
        self.subfamily = subfamily
        self.name = name
        self.color = color
        self.spec_location = spec_location
        self.location = spec_location if spec_location else Pet.gen_location     # для понимания имеем три переменные: location, spec_location, gen_location
        # logic: self.spec_location = spec_location будет или None или значение (если передано)
        # --> конечный self.location будет или self.spec_location, если не None (то есть если передан) или class.gen_location
        Pet.pets_created += 1

# Обычный метод - работает с экземпляром
    def bark(self, age):
        print(f"{self.name} says: Bark! I am {age} years old dog, there {Pet.pets_created} {self.pets_created} dogs")   # Rocky says: Bark! I am 13 years old dog, there 4 4 dogs
        # можно Pet.pets_created и self.pets_created
        # если только self.pets_created не будет переопределена где-нибудь в коде.
        # в обычном методе (self) нельзя использовать {cls.pets_created} напрямую

    def create_concat(self, number):
        concat = (self.family + str(number))
        return concat

    def call(self, contact):
        call = contact + " calling " + "the pet by its " + self.name
        return call

# Метод класса - работает с классом
    @classmethod
    def get_total_pets(cls):                        # 1. получить значение
        return cls.pets_created

    @classmethod
    def change_default_color(cls, new_color):       # 2. изменить значение
        cls.color = new_color  # меняем для всех будущих объектов

    # Метод класса - метод класса - фабрика для создания объектов по умолчанию
    @classmethod                                    # 3. создать объекты - фабрика
    def create_default_pet(cls, family, subfamily):     # должны указать family, subfamily, а цвет наследуем, если не указываем другой
                                                        # cls здесь - это сам класс Pet (или любой класс-наследник)
        return cls(family, subfamily, "Zhuchka", cls.default_color)     # Dog Laika Zhuchka brown SPb
# Почему в методе create_default_pet не используем self.family?
# Ответ: Потому что create_default_pet — это классовый метод (@classmethod), а не метод экземпляра!
# Здесь НЕТ self, потому что нет конкретного экземпляра! cls - это сам класс Pet
# Ключевые различия:
    #                               Метод экземпляра	    Классовый метод (@classmethod)
    # Первый параметр	            self (экземпляр)	    cls (сам класс)
    # Вызывается от	Экземпляра:     obj.method()	        Класса: Class.method()
    # Имеет доступ к	            Атрибутам экземпляра	Только атрибутам класса
    # Может создавать	            -	                    Новые экземпляры
# Вопрос 2: Почему cls.default_color, а не self.default_color?
# Ответ: По той же причине — это классовый метод!
    # СуммируяЖ:
    # self — для работы с конкретным объектом (методы экземпляра)
    # cls — для работы с классом в целом (классовые методы)

    @classmethod
    def create_default_new_species(cls, family):
        return cls(family, "Male", "Oleg", "White")  # Human Male Oleg White class_location


    def display_info(self):
        return f"{self.family} {self.subfamily} {self.name} {self.color} {self.location}"


print('Использование - создание объектов, используя __init__, передаем конкретные атрибуты')
rocky = Pet("Family", "Subfamily", "Name")
buddy = Pet("Fish", "Anyone", "Buddy", "blue", "Moscow")
print(rocky.display_info()) # Ожидаем: Family Subfamily Name ins_color class_location.
                            # Получили: Family Subfamily Name ins_color class_location
print(buddy.display_info())
print(rocky.create_concat(10))  # Family10
print(rocky.call('Mom'))        # Mom calling the pet by its Name
rocky.bark(13)  # Name says: Bark! I am 13 years old dog, there 2 2 dogs (работает с экземпляром)

print('Использование - создание объектов, используя фабрику объектов, передаем конкретные атрибуты')
katty = Pet.create_default_pet("Dog", "Laika")
betty = Pet.create_default_new_species("Human")
print(katty.display_info()) # Ожидаем:  Dog Laika (передано)
                                        # Zhuchka (назначено в return)
                                        # class_color (не передано, не дано в return, берется из класса по умолчанию)
                                        # class_location (не передано, дано в return как cls.default_color - взято из класса)
                            # Получили: Dog Laika Zhuchka class_color class_location

print(betty.display_info()) # Ожидаем:  Human (передано)
                                        # Male (назначено в return)
                                        # Oleg (назначено в return)
                                        # White (назначено в return)
                                        # class_location (не передано, не назначено в return - взято из класса)
                            # Получили: Human Male Oleg White class_location class_location

# Оба созданы через фабричный метод: family передали, ряд атрибутов переназначили в __init__, указав другой в return
# во всех случаях, можно не указывать один из параметров ни в передаваемых, ни в return - берутся из __init__
# то есть брать из аттрибутов класса с помощью особого патерна конструктора __init__

print(Pet.get_total_pets()) # 4 - взят атрибут из класса


# Почему не cls.pets_created += 1, а Pet.pets_created += 1
#  def __init__(self, name):
#         self.name = name
#         cls.pets_created += 1  # ОШИБКА! NameError: name 'cls' is not defined
#         Pet.pets_created += 1  # Правильно
# Потому что cls - это параметр, который автоматически передается только в методы с декоратором @classmethod
# Мы не можем использовать cls в __init__ без декоратора @classmethod, потому что __init__ является методом экземпляра, а не методом класса
# В методах экземпляра первым параметром идет self (экземпляр), и у нас нет доступа к cls (классу) как в методах класса.

print('Фабричные методы vs __init__')
# Действительно, это два способа создать объект:"""

class Car:
    color = "black"

    def __init__(self, brand, model, color="white"):
        self.brand = brand
        self.model = model
        self.color = color

    @classmethod                            # 3. создать объект
    def create_tesla(cls, brand):
        return cls(brand, "Tuk")

    @classmethod
    def create_new(cls, brand):             # 3. создать объект
        return cls(brand, "Tuk", cls.color)

    def display_info(self):
        return f"{self.brand} {self.model} {self.color}"

# Способ 1: Прямое создание через __init__
car1 = Car("Tesla", "Model S", "red")   # Tesla Model S red

# Способ 2: Создание через фабричный метод
car2 = Car.create_tesla("Model S")  # внутри все равно вызовется __init__, brand передан, model взят из return, цвет берется из __init__
# если хотим, чтобы цвет брался из атрибута класса, то это надо указать в return, в данном случае, через создание нового метода
car3 = Car.create_new("Model X")

print(car1.display_info())
print(car2.display_info())  # Model S Tuk white
print(car3.display_info())  # Model X Tuk black

print('Constructor - __init__')
"""There's a method we can use that is more flexible when creating different instances from a class. It's called the constructor method
The constructor method looks like __init__() and allows us to set unique values for the class variables when we create an instance
Instead of a class definition - will always have the same, a constructor method allows to specify what we want when creating it
When create an instance from the class definition, we can pass unique values inside the parentheses, like with yellow here
"""


class New_Pet:
    size = "L"

# Just like with regular class methods, we need to add self as the first parameter to the constructor method
# Next, add the parameters for the custom values we want to set when we create the instance, like with color here
# Then set the value by coding self, ., the parameter name, and then equating it to the parameter name again. This sets the value
# When we create an instance from the class definition, we add the values we want to set inside parentheses, like here with "red"
# We can access the parameters from other places in the class definition by using self, like print(self.color) here

    def __init__(self, color):
        self.color = color  # here we set the class variables to be the parameters of the constructor method using the keyword self

    def display_color(self):
        print(self.color)

rocky = New_Pet("yellow")
print(rocky.color)      # yellow
print(rocky.size)       # L
rocky.display_color()   # yellow from  print(self.color)

"""Code len(books) to store the length of the list in a variable."""

class BookSeries:
    def __init__(self, name, books):
        self.name = name
        self.books = books
        self.num_books = len(books)


    def print_name(self):
        print(self.name)


    def print_books(self):
        print(self.books)


hg = BookSeries("Hunger Games", ["The Hunger Games", "Catching Fire", "Mockingjay"])

hg.print_books()
print(hg.num_books)

# ['The Hunger Games', 'Catching Fire', 'Mockingjay']
# 3

print('Book case')
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def checkout(self):
        if self.available:
            self.available = False
            return True             # "Успешно забронировали/взяли"
        else:
            return False            # "Не удалось забронировать (уже занято)"

    def checkin(self):
        if self.available == False:
            self.available = True
            return True
        else:
            return False


    def display_info(self):
        print(f'Book information: {self.title}, {self.author}, {self.available}')

book = Book("If tomorrow comes", "Sidney Shelton")
result = book.checkout() # выдали
book.display_info() # статус книги: Book information: If tomorrow comes, Sidney Shelton, False
print(result)       # статус операции: True

result = book.checkout()    # еще раз выдаю
print(result)               # статус операции: False

result = book.checkin() # получили книгу
book.display_info()         # статус книги: Book information: If tomorrow comes, Sidney Shelton, True
print(result)               # статус операции: True
result = book.checkin()
print(result)               # статус операции: False

print('Dog case')
"""In OOP, we group together related data and functions in the same object. We call this encapsulation"""
class Dog:
    hungry = True

    def eat(self):
        self.hungry = False


dog = Dog()
dog.eat()
print(dog.hungry)   # False
Dog.hungry = False
doggy = Dog()
print(doggy.hungry)
# False - смогли поменять атрибут класса прямым образом - все последующие объекты будут наследовать измененный атрибут

# В этом примере инкапсуляция проявляется в том, что:
# Данные (hungry) и методы (eat()) объединены внутри класса Dog
# Логика изменения состояния скрыта внутри метода - внешний код вызывает eat(), не заботясь о том,
# как именно меняется состояние.

# В Python конструктор (__init__) необходим в следующих случаях:
    # 1. Когда нужно передать начальные параметры
    # 2. Когда нужно создать независимые копии атрибутов
    # 3. Когда нужны вычисляемые значения при создании
        # class Person:
#           def __init__(self, birth_year):
#           self.birth_year = birth_year
#           self.age = datetime.datetime.now().year - birth_year
#           self.can_vote = self.age >= 18
    # 4. Когда нужно выполнить код инициализации

# Более наглядный примеры инкапсуляции:
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance    # Приватное поле (два подчеркивания)
                                    # account.__balance = 1000000  # Ошибка! Нельзя напрямую изменить

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Внесено {amount}. Новый баланс: {self.__balance}"
        return "Сумма должна быть больше нуля"

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"Снято {amount}. Остаток: {self.__balance}"
        return "Недостаточно средств или неверная сумма"

    def get_balance(self):
        return f"Баланс: {self.__balance}"

# Использование
account = BankAccount("Иван", 1000)
print(account.get_balance())  # Баланс: 1000
account.deposit(500)
print(account.get_balance())  # Баланс: 1500

# account.__balance = 1000000  # Ошибка! Нельзя напрямую изменить

"""In FP, code is not encapsulated"""

def getDistance(mph, h):
  return mph * h

mph = 60
h = 2
print(getDistance(mph, h))  # 120   # все меняется напрямую

print('Encapsulated - Runners')
class Distance:
    __total_distance_run = 0
    __total_time_run = 0
    __runners = 0

    def __init__(self, name):
        self.name = name
        self.__last_run = 0
        self.__last_time = 0
        self.__distance_run = 0
        self.__time_run = 0
        Distance.__runners += 1


    def add_run(self, km, min):
        self.__last_run = km
        self.__last_time = min
        self.__distance_run += km
        self.__time_run += min
        Distance.__total_distance_run += km
        Distance.__total_time_run += min

    def get_runner_stats(self):
        return f"Runner: {self.name}\n"\
               f"Last run {self.__last_run} km for {self.__last_time} min\n"\
               f"Runner's total run {self.__distance_run} km for {self.__time_run} min\n"\
               f"Average speed: {round(self.__distance_run / self.__time_run, 2)} km/min"

    @classmethod                                    # 1. получить значение атрибута класса
    def get_global_stats(cls):
        return f"Runners: {Distance.__runners}\n"\
               f"Total run: {Distance.__total_distance_run} km\n"\
               f"Total time run: {cls.__total_time_run} min\n"\
               f"Average speed: {round(cls.__total_distance_run / cls.__total_time_run, 2)} km/min"


oleg = Distance('Oleg')
ivan = Distance('Ivan')
oleg.add_run(5, 25)
oleg.add_run(4, 20)
ivan.add_run(10, 35)
result = oleg.get_runner_stats()
print(result)
print("="*50)
# Runner: Oleg
# Last run 4 km for 20 min
# Runner total 9 km for 45 min
# Средний темп: 0.2 km/min
print(ivan.get_runner_stats())
print("="*50)

print(Distance.get_global_stats())
print("="*50)
# Runners: 2
# Total run: 19 km
# Total time: 80 min
# Средний темп: 0.2375 km/min

# Подход 1 (с параметрами в init):
# python
# def __init__(self, name, distance_run=0, time_run=0):
#     self.name = name
#     self.__distance_run = distance_run    # начальная дистанция
#     self.__time_run = time_run            # начальное время
#     self.__st_dr = distance_run           # личная статистика
#     self.__st_tr = time_run               # личная статистика
# Когда использовать: Когда бегун может начать не с нуля (например, уже имел пробежки до учета в программе)
# python
# # Бегун уже пробежал 50 км за 300 мин до начала учета
# oleg = Distance('Олег', 50, 300)

# Подход 2 (без параметров в init):
# python
# def __init__(self, name):
#     self.name = name
#     self.__last_run_distance = 0
#     self.__last_run_time = 0
#     self.__total_personal_distance = 0
#     self.__total_personal_time = 0
# Когда использовать: Когда все бегуны начинают с нуля в вашей системе
# python
# # Всегда начинаем с нуля
# oleg = Distance('Олег')  # неявно = 0, 0

# Разница действительно в том, нужна ли гибкость при создании объекта.
# Если все бегуны всегда начинают с 0 → можно убрать параметры из __init__
# Если нужна возможность задать начальные значения → оставляем параметры
# Если хотите максимальную гибкость → используйте параметры со значениями по умолчанию


"""We use inheritance to make our code efficient. Through inheritance, classes receive methods from other classes
Inheritance lets us create classes that have different properties and behaviors without coding each one from scratch"""
print('Child Description')
class Parent:
    def __init__(self, height, width, eyes="green"):
        self.height = height
        self.width = width
        self.eyes = eyes
        self.status = "single"
class Child(Parent):
    def __init__(self, name, height, width, eyes):
        super().__init__(height, width, eyes)  # без super() не идет в родительский класс в __init__, однако см. ниже...
                            # Вызываем Parent.__init__ но ничего не передаем
        self.name = name
        self.age = 21

    def get_child(self):
        return f"{self.name} {self.age} {self.height} {self.width} {self.eyes} {self.status}"

child = Child('Nikita', 180, 30, 'grey') # передаем все аргументы, как определены в обоих __init__
                                # та часть аргументов, что идет в родительский __init__ указываем в super().__init__()
                                # по результату объекту присваиваются атрибуты из обоих конструкторов:
                                # как переданные так и указанные по умолчанию и не измененные
print(child.get_child())    # Nikita 21 180 30 grey single - BINGO!!!
print(child.eyes)   # green
print(child.age)    # 21

"""Let's look at how a class can inherit methods from another (methods & class attributes can, parent's __init_ attributes can not
When defining the class we add parentheses with the class that we're inheriting"""


class Parent:
    eyes = "green"

    def __init__(self):
        self.height = 180
    def greet(self):
        return f"Hi {Parent.eyes}!"

    @classmethod                            # 1. получить значение атрибута класса
    def cls_greet(cls):
        return f"Hi class {cls.eyes} eyes!"

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.age = 7

    def next_year_age(self, add):
        return self.age + add

    def get_it_all(self):
        return self.age, self.height

    def get_it_all_add(self, add):
        return f"{self.next_year_age(add)} {self.height}"

# Упрощенный вариант: ничего не передаем, но имеем доступ ко всем атрибутам и методам
child = Child()
print(child.greet())            # Hi green!
print(child.cls_greet())        # Hi class green eyes!
print(child.age)                # 7
print(child.next_year_age(3))   # 10
print(child.get_it_all())       # (7, 180) - с добавлением super().__init__(), получили доступ к атрибутам родителя,
                                # результат дан в кортеже, который в последующем надо распаковать
a, b = child.get_it_all()
print(a, b)                     # 7 180

print(child.get_it_all_add(1))  # 8 180


"""We can use the concept of inheritance to reuse parts of code in our classes, making our code more readable and efficient"""


class Person:
    def __init__(self, name, age):  # 2. Вызов Person.__init__(self, "Nurse Sam", 23)
        self.name = name  # self.name = "Nurse Sam"  # Устанавливаем атрибуты
        self.age = age  # self.age = 23 # Устанавливаем атрибуты

    def greet(self):  # 3. Вызов person1.greet()
        print(f"Hi, {self.name}, are you {self.age}!")
        # self.name = "Nurse Sam", self.age = 23
        # Вывод: "Hi, Nurse Sam, are you 23!"

class Nurse(Person):
    def __init__(self, name, age):
        super().__init__("Nurse " + name, age)  # 1. Вызываем Person.__init__ передаем:
                                                    # "Nurse " + name в name __init__ , класса class Person:
                                                    # age в параметры
    def intro(self):
        print("Hi, I'm", self.name, "My age:", self.age)


person1 = Nurse("Sam", 23)
person2 = Person("Tom", 30)

person1.intro()  # Hi, I'm Nurse Sam My age: 23
person1.greet()  # Hi, Nurse Sam, are you 23!
person2.greet()  # Hi, Tom, are you 30!

# super().__init__() получает и передает атрибуты объекта (name, age)
# Метод greet() читает эти атрибуты позже, когда вызывается, после Person __init__
# Данные передаются через атрибуты объекта, при этом атрибуты формируются из обоих __init__, а не напрямую в методы

"""We want Student to function like Person, except have a major. If we create a new Student class, we end up repeating the code from Person"""

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def greet(self):
    print("Hi!")

class Student:
  def __init__(self, name, age, major):
    self.name = name
    self.age = age
    self.major = major

  def greet(self):
    print("Hi!")

"""Instead, it makes more sense in this case to create a subclass that inherits Person's greet() method by coding (Person) after Student
To make sure Student will have the same properties as Person, we have to code super().__init__(name, age), передавая name, age
super().__init__(name, age). super refers to Student's parent class, Person and Person's constructor
to set the name and age properties"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hi!")


class Student(Person):
    def __init__(self, name, age, major):
        super().__init__(name, age)
        self.major = major

"""We can now create objects that own properties and inherit methods from both Student and Person"""

student = Student("Sam", 23, "chemistry")
print(student.major)    # chemistry
student.greet() # Hi!

"""Call super().__init__ with name and age so that instances of Parent receive these properties."""


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Parent(Person):
    def __init__(self, name, age, kids):
        super().__init__(name, age)
        self.kids = kids

"""Sally is a 40-year-old mother of two kids. Create a new instance that encapsulates her information"""
parent = Parent("Sally", 40, 2)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self, child):
        return f'Hi, {self.name} of {self.age}, {child}'

class Professor(Person):
    def __init__(self, name, age, subject):
        super().__init__("Professor " + name, age)  # watch out for Professor
        self.subject = subject

class Tutor(Professor):
    def __init__(self, name, age, subject, group):
        super().__init__("Tutor " + name, age, subject)
        self.group = group

johan = Professor('Johan', 59, 'math')
print(johan.greet('I will be your professor'))  # Hi, Professor Johan of 59, I will be your professor

nikita = Tutor('Nikita', 21, 'math', 313)
print(nikita.greet('I will be your tutor'))     # Hi, Professor Tutor Nikita of 21, I will be your tutor

print('Abstracting objects')

"""Let's use OOP to model a complicated object, like a car. When we drive a car, we don't need to understand its inner mechanics.
Similarly, when working with code, we want to understand the core methods without being bogged down by details
A car does a lot of things at the same time. For example, a car injects and ignites fuel thousands of times a minute just to stay running
Modeling a car in Python works the same. However, repeatedly calling methods can make it harder to read and use"""

class Car:
  def injectFuel(self):
    print('Spraying fuel')

  def igniteFuel(self):
    print('Boom!')

car = Car();
car.injectFuel()
car.igniteFuel()
car.injectFuel()
car.igniteFuel()

"""Cars do all of this low-level functionality for us, and we only have to start them up. Hiding these details is called abstraction
We implement abstraction in OOP by writing a few core functions that handle all of the low-level work
Abstraction allows other developers to use a class without having to know what low-level methods it has or how they even work"""

print('Abstraction with a car case')
class Car:
    def __init__(self):
        self.on = False

    def injectFuel(self):
        print('Spraying fuel')

    def igniteFuel(self):
        print('Boom!')

    # Abstract this class by creating a startUp() method that injectFuel and igniteFuel
    def startUp(self, times):
        run = 1
        self.on = True      # 0
        while self.on:      # while self.on <= times:
            self.injectFuel()
            self.igniteFuel()
            print(f'it was my {run} round')
            run += 1        # elf.on += 1
            if run == times:
                break
        print(run)

car = Car()
car.startUp(5)


class Coffeemaker:
    def heatWater(self):
        print('Heating water')

    def brew(self):
        print('Adding water to grounds')

    def filterCoffee(self):
        print('Filtering coffee')

    def makeCoffee(self):       # core method
        self.heatWater()
        self.brew()
        self.filterCoffee()

coffeMaker = Coffeemaker()
coffeMaker.makeCoffee()

"""Heating water
Adding water to grounds
Filtering coffee"""

print('Polymorphic Objects')

"""Here we see lion meowing which is wrong. We want different behavior of speak() based on its class. This is called polymorphism"""


class Feline:
    def speak(self):
        print("Meow")


class Cat(Feline):

    def lick(self):
        print("Licking paw")


class Lion(Feline):

    def prey(self):
        print("Pounces on prey")


cat = Cat()
cat.speak()     # Meow
lion = Lion()   # Meow
lion.speak()    # Meow - it is not what we want

"""A subclass can override the methods it inherits from its superclass. We simply set the same name method on the subclass
Polymorphism ensures that the proper method will be executed based on the calling object’s class"""

class Feline:
    def speak(self):
        print("Meow")   # Meow


class Cat(Feline):
    def lick(self):
        print("Licking paw")


class Lion(Feline):
    def prey(self):
        print("Pounces on prey")
    def speak(self):    # How? Defining the inherited method in the subclass and changing its behaviour
        print("ROAR!")  # ROAR!

cat = Cat()
cat.speak()     # Meow
lion = Lion()
lion.speak()    # ROAR!

"""Create a core method that handles the low-level functionality of changing slides after displaying each one"""

class Slideshow:
    def __init__(self, slides):
        self.slides = slides
        self.current = 1

    def view_next_slide(self):
        self.current += 1

    def play(self):
        while self.current <= self.slides:
            print('Slide', self.current, "of", self.slides)
            self.view_next_slide()

slideshow = Slideshow(5)
slideshow.play()

print('Task')

class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


    def checkout(self):
        if self.available:
            self.available = False
            return True
        else:
            return False


    def return_book(self):
        self.available = True


    def display_info(self):
        print(f"Title: {self.title}\nAuthor: {self.author}\nAvailable: {'Yes' if self.available else 'No'}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for book in self.books:
            Book.display_info(book)

    def get_book_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None


book1 = Book('Title1', 'Aithor1')
book2 = Book('Title2', 'Aithor2')
book3 = Book('Title13', 'Aithor3')

books = [book1, book2, book3]

library = Library()

for book in books:
    library.add_book(book)

library.display_books()
result = library.get_book_by_title('Title2').title
print(result)

"""Объекты класса Book - это не последовательности (не списки, не кортежи). 
У них есть атрибуты, но к ним нельзя обращаться по индексу [0], [1]"""


