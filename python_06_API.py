"""Application programming interfaces, also known as API, facilitate communication between two programs.
APIs send requests from a sender program to a receiver program, and send responses from the receiver to the sender program.

To interact with databases, we need to write code. An API allows us to do that in a simpler way.
But you need to use the correct method to perform actions. To retrieve data, we use GET.

We can insert data into a database using POST requests.
Unlike GET requests, we need to send a body with the information for POST requests. See the request below

When working with Python, we use the requests library to create requests

You write a script to send data to a web server, what is the correct role for each involved party?
    Your script is the sender, the server's endpoint is API, the server is a receiver
    Endpoint (конечная точка) - это конкретный URL-адрес или URI (Uniform Resource Identifier),
    на который ваш скрипт (sender) отправляет запросы для взаимодействия с API сервера (receiver)
    Endpoint - это уникальный URL, который:
        Принимает HTTP запросы (GET, POST, PUT, DELETE, etc.)
        Выполняет определенную функцию на сервере
        Возвращает ответ клиенту
    Примеры endpoints - разные endpoints одного API:
# 1. Получить информацию о пользователе
GET https://api.example.com/users/123
# 2. Создать нового пользователя
POST https://api.example.com/users
# 3. Обновить пользователя
PUT https://api.example.com/users/123
# 4. Удалить пользователя
DELETE https://api.example.com/users/123

Суть API:
API - это мост между разными программами, который позволяет им общаться, не зная внутреннего устройства друг друга.
Программа знает только "как попросить" (правила), но не "как выполняется" (реализация).
API - это прежде всего контракт/интерфейс, который определяет правила взаимодействия,
а реализация этого контракта - уже программа.

Технические уровни API:
Интерфейс (правила):
    # Документация API говорит:
    # - Endpoint: POST /users
    # - Тело запроса: {"name": "string", "email": "string"}
    # - Ответ: {"id": 123, "name": "string", "email": "string"}
Реализация (программа):
    # Серверный код, который реализует эти правила
    @app.route('/users', methods=['POST'])
    def create_user():
        data = request.get_json()  # Получаем данные по правилам API
        user = User.create(name=data['name'], email=data['email'])  # Обрабатываем
        return jsonify({'id': user.id, 'name': user.name, 'email': user.email})  # Возвращаем по правилам
"""

"""The requests library in Python is used for making HTTP requests to a specified URL.
The requests library will make it simple whether you're trying to access a website's data or interact with a web service

We then can call requests.get() and pass it a URL to make an HTTP GET request.
HTTP GET requests are the most common type of request, primarily designed to retrieve data from a given resource.

The get() function returns a response we can save in a variable.
The response object has a status code and data or an error attached.
"""

import requests

url = "https://rickandmorty.mimo.dev/api/character/1"
response = requests.get(url)
print(response)                 # <Response [200]>

"""To get to the data, we need to parse the response object. We do that with .json().
The parsed data is a dictionary of keys and values."""

url = "https://rickandmorty.mimo.dev/api/character/1"
response = requests.get(url)
data = response.json()
print(type(data))   # <class 'dict'>
print(data) # {'id': 1, 'name': 'Rick Sanchez', 'status': 'Alive', 'species': 'Human', 'type': '', 'gender': 'Male', ...}
print('KEYS')
for key in data:
    print(key, end=" ")         # id name status species type gender origin location image episode url created VALUES
print('VALUES')
for key in data:
    print(data[key], end=" ")   # 1 Rick Sanchez Alive Human  Male {'name': 'Earth (C-137)', 'url': 'https://rickandmorty.mimo.dev/api/location/1'}...
print(data['name'])             # Rick Sanchez

"""We can access the values as with any other dictionary we work with."""

url = "https://rickandmorty.mimo.dev/api/character/1"
response = requests.get(url)
data = response.json()

print(data["name"])     # Rick Sanchez
print(data["status"])   # Alive

"""Working with web APIs involves sending and receiving data over the internet.
When working with the response, we need to ensure the integrity of the data. That's what the status code is used for
The response object has a status_code attached to it. We should check if it is equal to 200 to ensure the data was retrieved successfully."""

url = "https://pokedex.mimo.dev/api/pokemon/pikachu"
response = requests.get(url)

if response.status_code == 200:
    print("Data successfully retrieved")        # Data successfully retrieved
else:
    print("Failed to retrieve data")

"""In some cases, we'll not get what we expect. For example, there is no Pokemon with the name Mimo.
We should always check for the status_code, and in case we encounter an error, we don't touch the data."""

url = "https://pokedex.mimo.dev/api/pokemon/pikachu"
response = requests.get(url)
    # requests.get(url) — отправляет HTTP GET-запрос на указанный URL:
    # GET — это один из HTTP-методов (предназначен для получения данных)
    # Метод get() обращается к серверу по указанному адресу
    # Что возвращается:
        # Сервер обрабатывает запрос и отправляет ответ
        # Метод get() возвращает объект Response, который содержит:
            # - Код статуса HTTP (200, 404, 500 и т.д.)
            # - Заголовки ответа
            # - Тело ответа (данные)

if response.status_code == 200:
    print("Data successfully retrieved")    # Data successfully retrieved

    pokemon_data = response.json()          # вызов метода, который преобразует ответ от сервера в формате JSON в структуры данных Python
    print(f"Name: {pokemon_data['name']}")  # Name: pikachu
    print(f"ID: {pokemon_data['id']}")      # ID: 25
else:
    print("Failed to retrieve data")

"""Instead of comparing the status code directly, we can also put the request call into a try block
We then add an except block to catch potential errors. Here, we take the error from the error object and use it as error

We should call raise_for_status on the response object to identify errors that we can then catch via the except block
Что делает response.raise_for_status():
    Этот метод проверяет, был ли HTTP-запрос успешным.
    Если статус-код ответа в диапазоне 200-299 (успех), метод ничего не делает, и ваш код продолжает выполняться как обычно.
    Если статус-код ответа в диапазоне 400-599 (ошибки клиента или сервера), метод генерирует исключение requests.HTTPError, 
    которое вы можете перехватить в блоке except."""

print('Response with Try & Except')

url = "https://pokedex.mimo.dev/api/pokemon/pikachu"
try:
    response = requests.get(url)    # 1. Запрос отправлен, ответ получен (даже если это 404 или 500).
    response.raise_for_status()     # 2. Проверка: если статус НЕ 200-299, летим в блок `except requests.HTTPError`.
    print("Data successfully retrieved")    # 3. Эта строка выполнится ТОЛЬКО если ответ был успешным.
    pokemon_data = response.json()          # 4. Мы уверены, что здесь response содержит валидный JSON.
    print(f"Name: {pokemon_data['name']}")
    print(f"ID: {pokemon_data['id']}")
except requests.HTTPError as error: # 3. Перехватываем ЧЕТКО ошибку HTTP и обрабатываем ее.
    print(error)                    # 404 Client Error: Not Found for url: https://pokedex.mimo.dev/api/pokemon/pikach

"""
import requests

response = requests.get("https://mimo.org/courses")
data = response.json()
print(data)     # предполагается возврат: { "courses": [{ "id": 1, "title": "Python" }, { "id": 2, "title": "HTML" }, ...]}
                # но пока получил ошибку: requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)


url = "https://mimo.org/users"

data = {
    "username": "test_user",
    "name": "tester"
}

response = requests.post(url, json=data)
print(response.json())      # предполагается возврат: { "success": true, "message": "User created successfully",
                            # "data": { "id": 123, "username": "test_user", "name": "tester" } }
"""

"""Back-end developers don't need to wait for front-end development to be completed to test their program.
They can test their program by simply sending requests to the API and checking if the responses are correct.

We've gone through GET and POST requests but there are still DELETE, PUT, and PATCH requests to learn about.
DELETE requests must have an identifier to let the API know what to delete. Like the identifier 6 here.

1. HTTP запрос в "сыром" формате (как он выглядит по сети), под капотом, при передаче по протоколу HTTP:
DELETE http://mimo.org/api/courses/6 HTTP/1.1
response:
HTTP/1.1 200 Deleted
{"courses": [{ "id": 1, "title": "Python" }, { "id": 2, "title": "HTML" }, ...]

2. Тот же запрос в коде Python:
url = "http://mimo.org/api/courses/1"
response = requests.delete(url)
response:
HTTP/1.1 200 Deleted
{"courses": [{ "id": 1, "title": "Python" }, { "id": 2, "title": "HTML" }, ...]
"""

"""PUT requests are similar to POST requests but they are used to replace an object previously created.
Since PUT requests are used to replace existing objects, they need identification to know which object to replace
request:
PUT https://mimo.org/users/1 HTTP/1.1
{"username": "test_User", "name": "tester"}
response:
HTTP/1.1 204 Replaced
{"username": "test_User", "name": "tester"}
"""

"""If an invalid identification or no identification is provided in a PUT request, a new object will be created.
The status code of the response will be 201 for object created and 204 for object replaced. 
Code a PUT request with no identification.

PUT https://mimo.org/users HTTP/1.1 
{"username": "test_User", "name": "tester"}

HTTP/1.1 201 Created
{
"username": "test_User",
"name": "tester"
}

When using a PUT request, it removes all existing data and inserts the data based on the body of the request.
Complete the PUT request without the name field. The user with 1 as their id will no longer have a value for name, it will become empty.

PUT https://mimo.org/users/1 HTTP/1.1
{"username": "test_User"}
HTTP/1.1 204 Replaced
{
"username": "test_User"
}"""

"""We use the put method to call a put endpoint using requests
    request:
url = 'http://blog.com/api/posts/1'
data = {
    'username': 'New name',
    'userId': 1
}
response = requests.put(url, json=data)
    response:
HTTP/1.1 204 Replaced
{
"username": "New name"
}
"""

"""PATCH requests are used to update some fields of an object so identification is needed to determine which object to update.
Values of all unmentioned fields will remain unchanged. Use 1 as the identification for the request below.

PATCH https://mimo.org/users/1 HTTP/1.1 
{ 
 "name": "Barry" 
}

request:
url = "http://example.com/api/tasks/123"

data = {
    "completed": True
}

response = requests.patch(url, json=data)

HTTP/1.1 204 Updated
{
"completed": true
}"""

"""Write the Python code to send a DELETE request to https://mimo.org/lessons to remove the lesson with the identification 1001.
import requests
response = requests.delete("https://mimo.org/lessons/1001")
print(response.status_code)
200"""

print('TASK')

import requests

option = 'people'

url = f"https://swapi.mimo.dev/api/{option}/"

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()                      # получаем список словарей (82 словаря)
    print(f"Number of entities: {len(data)}")   # Number of entities: 82
except requests.HTTPError as e:
    print(e)
if len(data) > 0:
    for item in data:
        print(item.items())     # # dict_keys(
        print(item.keys())      # dict_keys(['name', 'height', 'mass', 'hair_color', 'skin_color',...])
                                # Это НЕ кортеж списков - скобки ['Luke Skywalker', '172', ...] это просто строка представления, которую выводит print()
                                # Реальный тип - dict_values объект
        print(item.values())
        print(list(item.values()))    # ['Luke Skywalker', '172', '77', 'blond', 'fair'...] - преобразовали в список
        for key in item:
            print(item[key], end=' ')   # Luke Skywalker 172 77 blond fair...
else:
    print("Unable to download data")

"""Что делает response.raise_for_status()?
Этот метод проверяет, был ли HTTP-запрос успешным.
Если статус-код ответа в диапазоне 200-299 (успех), метод ничего не делает, и ваш код продолжает выполняться как обычно
Если статус-код ответа в диапазоне 400-599 (ошибки клиента или сервера), метод генерирует исключение requests.HTTPError, 
которое вы можете перехватить в блоке except
"""

"""
1. print(item.values()) - Вывод объекта dict_values
print(item.values())  # dict_values(['Luke Skywalker', '172', '77', 'blond', 'fair',...])
Особенности:
Тип данных: dict_values - это специальный объект-представление (view) словаря
Содержимое: Показывает все значения словаря в виде коллекции
Использование в памяти: Экономит память, так как не создает копию данных
Дальнейшее использование: Нельзя напрямую индексировать, но можно преобразовать в список
python
values = item.values()
print(type(values))  # <class 'dict_values'>
    # Так НЕ сработает:
    # print(values[0])  # TypeError: 'dict_values' object is not subscriptable
    
    # А так сработает:
    for item in data:
        values = item.values()
        values_list = list(values)
        print(values_list[0])  # 'Luke Skywalker'
    
Использование:
    Для быстрого просмотра всех значений
    print("Values:", list(item.values()))
    
    Для проверки наличия значения
    if 'Luke Skywalker' in item.values():
        print("Found Luke!")
    
    Для передачи в функции, ожидающие итерабельность
    total_chars = sum(len(str(val)) for val in item.values())
    
2. Цикл for key in item: - Поэлементный перебор
for key in item:
    print(item[key], end=' ')  # Luke Skywalker 172 77 blond fair...
Особенности:
Тип данных: Выводятся отдельные строки (тип str)
Содержимое: Каждое значение выводится по отдельности
Контроль формата: Полный контроль над разделителями, форматом
Дальнейшее использование: Можно обрабатывать каждое значение индивидуально

Использование:
    Для форматированного вывода
    for key in item:
        print(f"{key}: {item[key]}")
    
    # Для фильтрации значений
    for key in item:
        if key == 'name':
            print(f"Name: {item[key]}")
    
    # Для обработки каждого значения
    for key in item:
        value = str(item[key]).upper()
        print(value, end=' | ')

Сравнительная таблица
Характеристика	            item.values()	            Цикл for key in item:
Тип вывода	                Объект dict_values	        Отдельные строки
Читаемость	                Компактный вывод	        Развернутый вывод
Контроль формата	        Минимальный	                Полный контроль
Производительность	        Быстрее для просмотра	    Медленнее для вывода
Дальнейшая обработка	    Требует преобразования	    Готовые строки
Память	                    Экономичная	                Использует больше памяти
"""


list_dict = [
    {'name': 'Oleg',
    'age': 59,
    'location': 'SPb'},
    {'name': 'Nikita',
    'age': 21,
    'location': 'Bonn'}
]

print(list_dict[0]['name']) # oleg

list_ages = [key['age'] for key in list_dict]
average_age = sum(list_ages) / len(list_ages)
print(list_ages)    # [59, 21]
print(average_age)  # 40.0



