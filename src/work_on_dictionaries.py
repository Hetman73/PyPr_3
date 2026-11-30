"""
1. Напишите функцию, которая будет принимать список словарей с данными о банковских операциях и строку поиска,
а возвращать список словарей, у которых в описании есть данная строка.
Примеры входа и вывода:

Вход (data): [{'id': 1, 'description': 'Перевод на карту'}, {'id': 2, 'description': 'Оплата связи'}]

Вход (search): "карт"

Выход: [{'id': 1, 'description': 'Перевод на карту'}]"""

import re


def process_bank_search(data: list[dict], search: str) -> list[dict]:
    """функцию, которая будет принимать список словарей с данными о банковских операциях и строку поиска,
    а возвращать список словарей, у которых в описании есть данная строка."""
    result = []

    safe_search = re.escape(search)  # перевод спец символов в обычный текст (ставит \ перед ними: \.)

    for item in data:
        # Защита от отсутствия ключа
        description = item.get("description", "")

        if re.search(
            safe_search, description, re.IGNORECASE
        ):  # флаг I или IGNORECASE отключит чувствительность к регистру букв при поиске.
            result.append(item)

    return result


# if __name__ == "__main__":
#     data = [{'id': 1, 'description': 'Перевод на карту'}, {'id': 2, 'description': 'Оплата связи'}]
#     search = 'карт'
#     print(process_bank_search(data, search))


""" Функция, которая будет принимать список словарей с данными о банковских операциях 
и список категорий операций, а возвращать словарь, в котором ключи — это названия категорий, 
а значения — это количество операций в каждой категории.
Категории операций хранятся в поле description. """

from collections import defaultdict


def process_bank_operations(data: list[dict], categories: list) -> dict:
    """Функция, которая  принимает список словарей с данными о банковских операциях
    и список категорий операций, а возвращает словарь, в котором ключи — это названия категорий,
    а значения — это количество операций в каждой категории."""

    # 1. Создаем словарь для подсчета.
    counts = defaultdict(int)  # создаст ключ (если его нет) и положит туда 0
    # 2. Проходим по всем операциям
    for item in data:
        # Безопасно достаем описание (вдруг его нет)
        description = item.get("description", "")

        # 3. Проверяем, есть ли описание в списке разрешенных категорий
        if description in categories:
            # Если есть — увеличиваем счетчик для этой категории на 1
            counts[description] += 1

    return dict(counts)


# if __name__ == '__main__':
#     # Тестовые данные
#     data = [
#         {'id': 1, 'description': 'Перевод'},
#         {'id': 2, 'description': 'Оплата'},
#         {'id': 3, 'description': 'Перевод'},
#         {'id': 4, 'description': 'Покупка'},
#         {'id': 5, 'description': 'Оплата'},
#         {'id': 6, 'description': 'Перевод'},
#         {'id': 7, 'amount': 500}
#     ]
#
#     # Список категорий, которые нас интересуют
#     categories = ['Перевод', 'Оплата', 'Снятие']
#
#     result = process_bank_operations(data, categories)
#     print(result)
