import json
import csv
from pathlib import Path



from src.utils import get_transactions_dict
from src.work_on_dictionaries import process_bank_search
from src.work_on_dictionaries import process_bank_operations
from src.transactions_csv import read_csv_to_dict
from src.transactions_excel import read_xlsx_to_dict
from src.processing import filter_by_state
from src.processing import sort_by_date
from src.generators import filter_by_currency
from src.widget import get_date
from src.widget import mask_account_card




def main_work_dictionaries():
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")

    # 1. Выбор файла (бесконечный цикл)
    while True:
        print("\nВыберите необходимый пункт меню:")
        print("1. Получить информацию о транзакциях из JSON-файла")
        print("2. Получить информацию о транзакциях из CSV-файла")
        print("3. Получить информацию о транзакциях из XLSX-файла")
        choice = input("Ваш выбор: ").strip()

        if choice == '1':
            print("Для обработки выбран JSON-файл.")
            file_format = 'json'
            # вызываем функцию чтения JSON
            transactions = get_transactions_dict("operations.json")
            print(f"DEBUG: Загружено транзакций из файла: {len(transactions)}")
            break
        elif choice == '2':
            print("Для обработки выбран CSV-файл.")
            file_format = 'csv'
            # вызываем функцию чтения CSV
            transactions = read_csv_to_dict("data/transactions.csv")
            break
        elif choice == '3':
            print("Для обработки выбран XLSX-файл.")
            file_format = 'xlsx'
            # вызываем функцию чтения XLSX
            transactions = read_xlsx_to_dict("data/transactions_excel.xlsx")
            break
        else:
            print("Неверный ввод. Пожалуйста, выберите 1, 2 или 3.\n")

    # 2. Фильтр по статусу (бесконечный цикл)
    statuses = ["EXECUTED", "CANCELED", "PENDING"]
    while True:
        print("\nВведите статус, по которому необходимо выполнить фильтрацию.")
        print(f"Доступные для фильтровки статусы: {', '.join(statuses)}")
        status_input = input("Ваш выбор: ").strip().upper()

        if status_input in statuses:
            print(f'Операции отфильтрованы по статусу "{status_input}"')
            filtered = filter_by_state(transactions, status_input)
            print(f"DEBUG: После фильтра по статусу осталось: {len(filtered)}")
            break
        else:
            print(f'Статус операции "{status_input}" недоступен.')

     # 3. Дополнительные вопросы

    print("Отсортировать операции по дате? Да/Нет.")
    choice = input("Ваш выбор: ").strip().lower()
    if choice in ['да', 'yes', 'y', 'д']:
        print("Отсортировать по возрастанию или по убыванию?")
        sort_choice = input("Ваш выбор: ").strip().lower()
        if sort_choice in ['по возрастанию', 'возрастание', 'asc']:
            filtered = sort_by_date(filtered, reverse=False)
        elif sort_choice in ['по убыванию', 'убывание', 'desc']:
            filtered = sort_by_date(filtered, reverse=True)
        else:
            print("Неверный выбор направления. Сортировка пропущена.")

      # 4. Только рублевые транзакции

    print("\nВыводить только рублевые транзакции? Да/Нет")
    choice = input("Ваш выбор: ").strip().lower()

    if choice in ['да', 'yes', 'y', 'д']:
        # вызываем функцию фильтрации по валюте (currency).
        filtered = filter_by_currency(filtered, "RUB")

      # 5. Поиск по слову

    print("\nОтфильтровать список транзакций по определенному слову в описании? Да/Нет")
    choice = input("Ваш выбор: ").strip().lower()

    if choice in ['да', 'yes', 'y', 'д']:
        search_word = input("Введите слово для поиска: ").strip()
        # вызываем функцию фильтрации по слову
        filtered = process_bank_search(filtered, search_word)

        # 6. Вывод результата
    print("\nРаспечатываю итоговый список транзакций...\n")

    if not filtered:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
    else:
        print(f"Всего банковских операций в выборке: {len(filtered)}\n")

        for tx in filtered:
            # Пропускаем пустые словари (которые есть в JSON)
            if not tx:
                continue

            # 1. Безопасно достаем дату и форматируем её
            raw_date = tx.get('date', '')
            date_str = get_date(raw_date)

            # 2. Безопасно достаем описание
            description = tx.get('description', 'Без описания')

            # 3. Безопасно достаем и маскируем отправителя
            from_acc = tx.get('from')
            from_masked = mask_account_card(from_acc) if from_acc else ""

            # 4. Безопасно достаем и маскируем получателя
            to_acc = tx.get('to')
            to_masked = mask_account_card(to_acc) if to_acc else "Получатель не указан"

            # 5. Формируем строку перевода
            if from_masked:
                transfer_str = f"{from_masked} -> {to_masked}"
            else:
                transfer_str = to_masked

            # 6. Безопасно достаем сумму и валюту (с учетом разницы JSON и CSV)
            if 'operationAmount' in tx:
                # Для JSON
                amount = tx['operationAmount'].get('amount', '0')
                currency = tx['operationAmount'].get('currency', {}).get('name', '')
            else:
                # Для CSV / XLSX
                amount = tx.get('amount', '0')
                currency = tx.get('currency_name', '')

            # 7. Печатаем результат
            print(f"{date_str} {description}")
            print(transfer_str)
            print(f"Сумма: {amount} {currency}\n")








if __name__ == "__main__":
    main_work_dictionaries()