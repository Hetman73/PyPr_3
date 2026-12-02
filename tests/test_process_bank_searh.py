import pytest
from src.work_on_dictionaries import process_bank_search



def test_search_found():
    # 1. Тест: находит ли функция совпадение
    data = [{'id': 1, 'description': 'Перевод на карту'}]
    # Ищем корень "карт", чтобы нашлась "карту"
    result = process_bank_search(data, "карт")
    assert len(result) == 1
    assert result[0]['id'] == 1

def test_search_not_found():
    # 2. Тест: возвращает ли пустой список, если ничего не найдено
    data = [{'id': 1, 'description': 'Оплата связи'}]
    result = process_bank_search(data, "карта")
    assert result == []

def test_search_no_description_key():
    # 3. Тест: не падает ли программа, если в словаре нет ключа 'description'
    data = [{'id': 1, 'amount': 500}] # Ключа 'description' нет!
    result = process_bank_search(data, "карта")
    assert result == [] # Должен вернуть пустой список, а не выдать ошибку KeyError


# if __name__ == '__main__':
#     test_search_found()
#     test_search_not_found()
#     test_search_no_description_key()
#     print("Все тесты пройдены успешно!")