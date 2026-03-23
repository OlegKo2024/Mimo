print('Working With Private APIs')

"""Environment variables store important settings, like passwords or access keys, outside of your code, making them easier and safer to manage
Environment variables in Python let you safely set key-value pairs for your code. This is very handy for storing sensitive information"""

import os
import dotenv

dotenv.load_dotenv()
api_key = os.getenv("MY_API_KEY")
print(api_key)      # 797037077:AAHYloau0tZil_Yk76-SWa-gsigtEZyl

"""Environment variables should always be securely stored to protect sensitive information.
You should never hardcode your API keys or passwords; the following example is for educational purposes to demonstrate 
their structure"""

# В .env файле вы создаете просто переменные, а не словарь Python.
# Это просто переменные в формате КЛЮЧ=значение
# API_KEY=12345-abcde-67890-fghij-12345
# SECRET_KEY=mysecretkey
# DATABASE_URL=postgresql://localhost/mydb
# DEBUG_MODE=true
# а не (ниже дано для демонстрации):
environment_variables = {
  "API_KEY": "12345-abcde-67890-fghij-12345",
  "SECRET_KEY": "mysecretkey"
}

print('Environment_variables')
print("Don't do the above! It's dangerous to expose sensitive information directly in your code!")

"""Instead of hardcoding sensitive information, we use environment variables set in the code execution environment but not hardcoded.
You can access a set in the environment via os.getenv("..."). 

You'll need the OS module to retrieve environment variables within your Python script.
You can access environment variables by using getenv and specifying the key (переменную) for the data you want to retrieve as the parameter
os is a powerful module. With its getenv function, we can retrieve a single environment variable at a time if we provide the key"""

print('Once again')
import os

api_key = os.getenv("MY_API_KEY")
print(api_key)      # 797037077:AAHYloau0tZil_Yk76-SWa-gsigtEZyl

"""Traditionally, developers used .env files to store environment variables.
However, more modern development environments, such as Mimo, provide a more user-friendly way to set up environment variables
The .env file is a text file that contains key-value pairs on separate lines.
API_KEY=12345-abcde-67890-fghij-12345 SECRET_KEY=mysecretkey.

If you save your environment variables in a .env file, you can use the dotenv library to load them into your environment.
Once loaded, you can access them using os.getenv in your code"""

print('Once more')
"""After importing the dotenv library, we can load the contents of the .env file using the load_dotenv method
Once we've loaded the .env file with the load_dotenv method, we can access the variables in it with os.getenv"""

import dotenv
import os

dotenv.load_dotenv()    # ✅ Загружает переменные из .env в системное окружение
api_key = os.getenv("MY_API_KEY")
print(f'After adding dotenv.load_dotenv(): {api_key}')  # After adding dotenv.load_dotenv(): 797037077:AAHYloau0tZil_Yk76-SWa-gsigtEZyl


"""When you create a project on Mimo, a modern development environment, you don't need to load the .env file.
The available environment variables are automatically accessible since the variables are preloaded for you."""

"""When working with environment variables in Python, there are multiple ways to load and access them, depending on your needs
We already looked at os.getenv, now, we'll explore os.environ. To access all environment variables, we use the os.environ dictionary. 
Every single environment variable is stored in this dictionary"""

import os

for key, value in os.environ.items():
    print(f"{key:30} - {value}")

# Что значит :30 в {key:30}?
# Число после двоеточия указывает минимальную ширину поля для вывода значения.
# Если текст короче 30 символов, он будет дополнен пробелами до указанной длины
    # print(f"{key:30} - {value}")
    # USERNAME                       - some_value
    #         ^ после USERNAME добавлено 22 пробела (до 30 символов)


# ALLUSERSPROFILE                - C:\ProgramData
# APPDATA                        - C:\Users\Olegko\AppData\Roaming
# COMMONPROGRAMFILES             - C:\Program Files\Common Files
# COMMONPROGRAMFILES(X86)        - C:\Program Files (x86)\Common Files
# ...
# MY_API_KEY                 - 797037077:AAHYloau0tZil_Yk76-SWa-gsigtEZyl

"""Remember os.environ is a dictionary. You can use it like any other dictionary. 
While os.getenv is a method that returns a value."""
# dotenv.load_dotenv() нужен в ОБОИХ случаях!
# dotenv.load_dotenv() загружает переменные из .env файла в операционную систему (в os.environ).
# После загрузки они становятся доступными через ЛЮБОЙ метод: через метод os.getenv(), или через словарь os.environ[]

# import os
# import dotenv
# dotenv.load_dotenv()  # загружаем .env файл
# # Это МЕТОД - принимает аргумент (строку с именем переменной)
# print(os.getenv("MY_API_KEY"))  # метод("ИМЯ_ПЕРЕМЕННОЙ")
# # Это СЛОВАРЬ - обращение по ключу
# print(os.environ["MY_API_KEY"])  # словарь[КЛЮЧ]

# os.getenv() и os.environ[] работают с одним и тем же словарем переменных окружения, но ведут себя по-разному при отсутствии ключа:

# os.getenv() возвращает None, если ключ отсутствует
    # api_key = os.getenv("MY_API_KEY")
    # if api_key is None:
    #     print("API ключ не найден!")
    #     api_key = "default_key"  # можно установить значение по умолчанию
    # или
    # Можно сразу указать значение по умолчанию
    # api_key = os.getenv("MY_API_KEY", "default_key")

# # os.environ[] выбрасывает KeyError, если ключ отсутствует
    # try:
    #     api_key = os.environ["MY_API_KEY"]
    # except KeyError:
    #     print("API ключ не найден!")
    #     api_key = "default_key"
    #
    # # Альтернатива - метод get() у словаря
    # api_key = os.environ.get("MY_API_KEY", "default_key")

# ВЫВОД:
# Для получения API ключей рекомендуется использовать os.getenv(), потому что:
    # Он безопаснее — не выбрасывает исключение при отсутствии ключа
    # Можно сразу указать значение по умолчанию
    # Код получается чище и короче
# os.environ лучше использовать когда нужно:
    # Работать со всеми переменными (итерация, проверка наличия)
    # Изменять переменные окружения
    # Удалять переменные


import os

try:
    api_key = os.environ["MY_API_KEY"]
    print(f'Using dict key: {api_key}') # Using dict key: 797037077:AAHYloau0tZil_Yk76-SWa-gsigtEZyl
except KeyError as ke:
    print(f'No variable found: {ke}')   # if no variable found: "MY_API_KEY"

"""You can set a default value for an environment variable in code, but never use a private key for this to ensure security.
When working with the os.environ dictionary, we can use the get dictionary method to also provide a default value if needed"""
# for environ, otherwise error
api_key = os.environ.get("NON_EXISTENT_KEY", "default_value")
print(api_key)      # default_value

# for getenv, otherwise None
api_key = os.getenv("NON_EXISTENT_KEY", "default_value")
print(api_key)      # default_value


secret_key = os.getenv("SECRET_KEY")
print(secret_key)  # None

print('Headers & body')

"""Let's explore how to make use of headers and the body in API requests to send data securely and customize the behavior of the requests
APIs often require authentication details to be sent through API headers. We can specify these headers while making the API request
Headers in an API request are typically defined as a dictionary, with each key representing the header name
"""

import requests

headers = {"api-key": "MY_SECRET_KEY"}

response = requests.get("http://mimo.org/api/exclusive_guest_book", headers=headers)
# data = response.json()
# print(f"Number of entities: {len(data)}")
# print(data.items())

"""We can directly pass the dictionary to the headers parameter without saving it in a variable first.
However, for readability, it's best to define headers separately, particularly if they are complex or reused across multiple requests"""

import requests

requests.get("http://mimo.org/api/exclusive_guest_book", headers={"api-key": "MY_SECRET_KEY"})

"""To access an API requiring authentication, include the credentials in the headers, or access will be denied.
In the header, we typically add authentication information, such as API keys, tokens, or other metadata needed for the request
Some APIs require data to be sent in the body of the request in addition to headers. We append it as json to the API call
In the body, we typically add the data, such as user input, JSON objects, or other content to be sent to the server
Adding the header and body is part of forming the API request. Depending on the endpoint, we must provide these 
to ensure the server understands and processes our request."""

import requests

headers = {"api-key": "MY_SECRET_KEY"}
body = {"my-message": "I was here!"}

requests.post("http://mimo.org/api/exclusive_guest_book", headers=headers, json=body)

print('Query in URL: filtering and sorting ')
"""Query parameters are key-value pairs added to a URL to send additional data to the server, often used for filtering, sorting, etc.
They are part of the URL and specify filters or options, while headers and the body carry metadata and data

After the ?, we specify the key, an equals sign =, and the value"""

url = "https://mimo.org/api/languages?popularity=high"  # ?popularity=high

"""We can also chain multiple query parameters together by separating them with an &"""

url = "https://mimo.org/api/languages?popularity=high&limit=1"  # ?popularity=high&limit=1

"""Adding query parameters is tedious. Luckily, we can define them as a dictionary as well. A dictionary like this below is much simpler to read and maintain
We can pass the dictionary with the query parameters as params to requests.get. This ensures the URL is properly formatted and makes the code cleaner and easier to maintain."""

import requests

params ={
    "popularity": "high",
    "limit": 1
}

response = requests.get("https://mimo.org/api/languages", params=params)
# print(response.json())

# Before we used this
# option = 'people'
# url = f"https://swapi.mimo.dev/api/{option}/"

"""Lastly, let's work with pagination through query parameters. Pagination limits the amount of data returned for better readability
Pagination is a technique that splits large datasets into smaller, manageable chunks (pages) to improve performance, 
usability, and readability. Instead of loading 10,000 records at once, you might show 20 records per page
The most common approach uses these parameters:
    limit (or pageSize) - how many items per page
    offset (or page, skip) - where to start
Example 1: Limit/Offset Approach
GET /api/users?limit=10&offset=0      # Page 1: items 1-10
GET /api/users?limit=10&offset=10     # Page 2: items 11-20  
GET /api/users?limit=10&offset=20     # Page 3: items 21-30    
Example 2: Page/Size Approach
GET /api/products?page=1&size=20      # Page 1: items 1-20
GET /api/products?page=2&size=20      # Page 2: items 21-40
GET /api/products?page=3&size=20      # Page 3: items 41-60
"""

import requests

params = {
    "page": 3
}

response = requests.get("https://mimo.org/api/exercises", params=params) # this constructs the URL: https://mimo.org/api/exercises?page=3

# Check what you get back:
print(f"Status Code: {response.status_code}")   # Status Code: 404 означает "Not Found"
print(f"URL called: {response.url}")            # URL called: https://mimo.org/api/exercises?page=3
print(f"Response headers: {response.headers}")  # Response headers: {'Access-Control-Allow-Origin': '*', 'Age': '5360', 'Cache-Control': 'public, max-age=0, must-revalidate'
# print(f"Response content: {response.json()}")   #

# assumed output:
# {
#   "exercises": [
#     {"id": 21, "title": "Exercise 21"},
#     {"id": 22, "title": "Exercise 22"},
#     {"id": 23, "title": "Exercise 23"}
#     // ... plus 7 more exercises (IDs 24-30) in the actual data
#   ],
#   "pagination": {
#     "page": 3,           // Current page number
#     "total_pages": 10,   // Total number of pages available
#     "has_next": true,    // Can go to page 4
#     "has_prev": true     // Can go back to page 2
#   }
# }

"""Complete the code by setting headers, params, and data correctly"""

import requests
import dotenv
import os

# Load environment variables from .env file
dotenv.load_dotenv()
# Get API key from environment variables in .env
api_key = os.getenv("MY_API_KEY")
if not api_key:                             # api_key = os.getenv("MY_API_KEY")  # если нет - вернет None
    raise ValueError("API key not found!")  # ValueError: API key not found!
# Use the actual API key variable in headers
headers = {'api_key': api_key}  # ✅ Now using the real key, can also be set as "Authorization": f"Bearer {api_key}"
params = {"search": "python"}
data = {"name": "John"}

url = "http://mimo.org/api/submit"

requests.post(url, headers=headers, params=params, json=data)


print("Response Handling")
"""Making the API call is only the first part; you also need to properly handle the response, check the status, and extract the data you need
When making an API call, we get back a response object that contains the status code, headers, and the actual content we receive"""

import requests

response = requests.get("https://pokedex.mimo.dev/api/pokemon/pikachu")
print(response) # <Response [200]>  # If we print the response object, we see the status code

"""Every response object includes a status code indicating the result of the request.
We access the status code using response.status_code:
    A 2xx status code indicates a successful request.
    Specific codes like 200 OK mean the request was processed correctly, 
    while 201 Created indicates a new resource was successfully created

    A 4xx status code indicates a client error, meaning the request was invalid or cannot be fulfilled.
    Examples include 400 Bad Request, 401 Unauthorized, and 404 Not Found."""

import requests

response = requests.get("https://pokedex.mimo.dev/api/pokemon/pikachu")
print(response.status_code)     # 200


print('How to work with json')

"""Let's explore how to work with JSON data in API responses, a common format for exchanging information between clients and servers
we need the very same response object to parse and work with JSON data returned from the API
We can unwrap the JSON data from this response using the json function
it often helps to print the full response data to check what we get
"""


import requests

response = requests.get("https://pokedex.mimo.dev/api/pokemon/pikachu")
data = response.json()
# print(data)     # {'abilities': [{'ability': {'name': 'static', 'url': 'https://pokedex.mimo.dev/api/ability/9/'}, 'is_hidden': False, 'slot': 1}...
print(data["abilities"]) # [{'ability': {'name': 'static', 'url': 'https://pokedex.mimo.dev/api/ability/9/'}, 'is_hidden': False, 'slot': 1}, {'ability': {'name': 'lightning-rod', 'url': 'https://pokedex.mimo.dev/api/ability/31/'}, 'is_hidden': True, 'slot': 3}]
print(data["name"]) # pikachu

"""In Python, JSON data is parsed into a dictionary-like structure, allowing you to access values using keys.
We define the key as a string inside square brackets to access the corresponding value in the dictionary
When working with JSON data, sometimes the top level is an array, meaning the entire response 
is a list of objects rather than a single one
[
{
"name": "bulbasaur",
"url": "https://pokedex.mimo.dev/api/pokemon/1/",
"id": "1"
},
{
"name": "ivysaur",
"url": "https://pokedex.mimo.dev/api/pokemon/2/",
"id": "2"
},
{
"name": "venusaur",
"url": "https://pokedex.mimo.dev/api/pokemon/3/",
"id": "3"
}
]

Once you've unpacked the array, you can loop through its elements or directly access an item by its index"""

import requests

response = requests.get("https://pokedex.mimo.dev/api/pokemon")
data = response.json()
count = 0
for pokemon in data:
    if count >= 3:
        break
    print(f"Name: {pokemon['name']}, ID: {pokemon['id']}")
    count += 1
# Name: bulbasaur, ID: 1
# Name: ivysaur, ID: 2
# Name: venusaur, ID: 3


"""You can directly access elements using their index if you're working with an array as the top-level structure"""
import requests

response = requests.get("https://pokedex.mimo.dev/api/pokemon")
data = response.json()
print(data)     # [{'name': 'bulbasaur', 'url': 'https://pokedex.mimo.dev/api/pokemon/1/', 'id': '1'}, {'name': 'ivysaur', 'url': 'https://pokedex.mimo.dev/api/pokemon/2/', 'id': '2'},
print(data[0])  # {'name': 'bulbasaur', 'url': 'https://pokedex.mimo.dev/api/pokemon/1/', 'id': '1'}

# Лучшая практика: комбинированный подход try - except and if - else:
    # import requests
# from requests.exceptions import HTTPError, ConnectionError, Timeout
#
# def make_api_request(url):
#     """
#     Комбинированный подход - лучшее из обоих миров
#     """
#     try:
#         response = requests.get(url, timeout=10)
#
#         # Проверяем HTTP статус через исключение
#         response.raise_for_status()
#
#         # Успешный ответ
#         return response.json()
#
#     except HTTPError as err:
#         # Специфичная обработка для разных статусов
#         if err.response.status_code == 404:
#             print(f"Ресурс не найден: {url}")
#             return None
#         elif err.response.status_code == 403:
#             print("Доступ запрещен - проверьте права")
#             return None
#         elif err.response.status_code == 429:
#             print("Слишком много запросов - превышен лимит")
#             return None
#         else:
#             print(f"HTTP ошибка {err.response.status_code}: {err}")
#             return None
#
#     except ConnectionError:
#         print("Ошибка соединения - проверьте сеть")
#         return None
#     except Timeout:
#         print("Таймаут запроса - сервер не отвечает")
#         return None
#     except Exception as e:
#         print(f"Неожиданная ошибка: {e}")
#         return None