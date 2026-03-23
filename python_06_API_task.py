import requests

url = "http://www.cbr.ru/dataservice"
def cbr_pub():
    try:
        print("Исследуем API ЦБ РФ\n")
        # 1. Получаем список доступных публикаций (категорий данных)
        print("1: Получаем список публикаций...")
        pub_response = requests.get(f"{url}/publications")
        pub_response.raise_for_status()
        pub_data = pub_response.json()
        print(type(pub_data))
        print(f"Найдено публикаций: {len(pub_data)}")
        pub_dict = {}
        for pub in pub_data:                            # pub_data - это список (list) словарей, а не словарь (dict)
            status = " (не активна)" if pub.get('NoActive') else ""
            print(f"ID: {pub['id']}, Название: {pub['category_name']}, "
                  f"Описание: {pub['pub_description'] if 'pub_description' in pub else 'Нет данных'}, "
                  f"Обновление: {pub['updated_time'] if 'updated_time' in pub else 'Нет данных'} {status}")
            pub_dict[pub['id']] = pub['category_name']  # or pub_dict.update({pub['id']: pub['category_name']})
        print(pub_dict)
        return pub_dict
    except requests.HTTPError as e:
        print(f"Error: {e}")


def cbr_pub_dataset(pub_id):
    pub_ds_response = requests.get(f"{url}/datasets?publicationId={pub_id}")
    pub_ds_response.raise_for_status()
    pub_ds_data = pub_ds_response.json()
    print(type(pub_ds_data))
    print(f"Найдено показателей: {len(pub_ds_data)}")
    for ds in pub_ds_data:
        print(f"ID показателя: {ds['id']}, Название: {ds['name']}, Type: {ds['type']}")
    for ds in pub_ds_data:
        print(f"\n🔍 Проверяем показатель ID {ds['id']} ({ds['name']})")
        msr_response = requests.get(f"{url}/measures?datasetId={ds['id']}")
        if msr_response.status_code == 200:
            msr_data = msr_response.json()
            measures = msr_data.get('measure', [])
            if measures:
                print(f"  ✅ Найдено разрезов: {len(measures)}")
                for measure in measures:
                    print(f"ID разреза: {measure['id']}, Название: {measure['name']}")
            else:
                print(f"  ❌ Нет разрезов (пустой список)")
        else:
            print(f"  ❌ Ошибка {msr_response.status_code}")


def get_currency_rates(pub_id, ds_id, y1, y2):
    """Получает курсы валют из публикации 34"""
    # Параметры для получения курсов
    params = {
        'publicationId': pub_id,  # Публикация "Курсы валют"
        'datasetId': ds_id,  # Можно попробовать разные ID
        'y1': y1,  # Начальный год
        'y2': y2,  # Конечный год
    }

    response = requests.get(f"{url}/data", params=params)

    if response.status_code == 200:
        data = response.json()
        print(f"Получено данных: {len(data) if isinstance(data, list) else 'структура'}")
        return data
    else:
        print(f"Ошибка: {response.status_code}")
        return None

if __name__ == '__main__':
    pub_dict = cbr_pub()    # Сохраняем результат функции - не cbr_pub(), тогда можем выводить названия из pub_dict.
                            # Проблема в том, что pub_dict определена внутри функции cbr_pub() и не видна в глобальной области видимости if __name__ == '__main__':
    pub_id = int(input('Выберите ID публикации: '))
    print(f"Выбрана публикация ID {pub_id} {pub_dict[pub_id]} Получаем список показателей (datasets)") # или {pub_dict.get(pub_id)}.
    cbr_pub_dataset(pub_id)
    ds_id = int(input('Выберите ID показателя: '))
    y_start = int(input('Введите год начала: '))
    y_end = int(input('Введите год окончания: '))
    print(f"Выбрана публикация ID {pub_id} {pub_dict[pub_id]}, показатель {ds_id} период с {y_start} по {y_end}")
    get_currency_rates(pub_id, ds_id, y_start, y_end)


# .get() - это встроенный метод словарей (dict) в Python, который безопасно извлекает значение по ключу
# значение = словарь.get(ключ, значение_по_умолчанию)
# Мой вариант (тернарный оператор): description = pub['pub_description'] if 'pub_description' in pub else 'Нет данных'
# Предложенный вариант: description = pub.get('pub_description', 'Нет данных').
    # Эти два варианта делают абсолютно одно и то же, но .get() - это:
        # Короче - меньше кода
        # Читаемее - сразу понятно назначение
        # Быстрее - выполняется на уровне C (немного эффективнее)
        # Идиоматичнее - это "pythonic way"

def fetch_data(option):
    url = f"https://swapi.mimo.dev/api/{option}/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print(f"Number of entities: {len(data)}")
        return data
    except requests.HTTPError as e:
        return None


def get_option_value(option):
    data = fetch_data(option)
    if data:
        for item in data:
            print(list(item.keys()))
            print(list(item.items()))
            for key in item:
                print(item[key], end=' ')
    else:
        print("Unable to download data")


def get_all_options_values(options):
    for option in options:
        data = fetch_data(option)
        if data:
            for item in data:
                for key in item:
                    print(item[key])
        else:
            print("Unable to download data")


# option = input("What StarWars data you'd like to explore? ").lower().strip()    # .strip() is a string method that removes whitespace from the beginning and end of a string.
# get_option_value(option)

options = [
    "people",  # персонажи (имя в поле 'name')
    "films",  # фильмы (название в поле 'title')
    "starships",  # космические корабли
    "vehicles",  # транспортные средства
    "species",  # виды существ
    "planets"  # планеты
]

# get_all_options_values(options)

"""
https://swapi.mimo.dev/api/people/
└─────┬────┘ └───┬──┘ └─┬─┘ └──┬──┘
   domain      path  API   endpoint
"""
