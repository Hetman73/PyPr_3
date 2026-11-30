from src.work_on_dictionaries import process_bank_operations


def test_simple_count():
    # Тест 1: Проверяем, что функция правильно считает количество
    data = [
        {'id': 1, 'description': 'Перевод'},
        {'id': 2, 'description': 'Перевод'},
        {'id': 3, 'description': 'Оплата'}
    ]
    categories = ['Перевод', 'Оплата']

    result = process_bank_operations(data, categories)

    assert result == {'Перевод': 2, 'Оплата': 1}


def test_ignore_other_categories():
    # Тест 2: Проверяем, что функция игнорирует то, чего нет в списке категорий
    data = [
        {'id': 1, 'description': 'Перевод'},
        {'id': 2, 'description': 'Покупка'}  # Этого слова нет в categories
    ]
    categories = ['Перевод']

    result = process_bank_operations(data, categories)

    # Ожидаем: только 1 перевод, 'Покупка' проигнорирована
    assert result == {'Перевод': 1}


def test_empty_data():
    # Тест 3: Проверяем, что на пустом списке программа не падает, а возвращает пустой словарь
    data = []
    categories = ['Перевод']

    result = process_bank_operations(data, categories)

    # Ожидаем: пустой словарь
    assert result == {}



# if __name__ == '__main__':
#     test_simple_count()
#     test_ignore_other_categories()
#     test_empty_data()
#     print("Все тесты пройдены успешно!")