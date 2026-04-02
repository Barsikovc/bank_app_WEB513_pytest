import json
from datetime import datetime

import requests


def get_operations_url(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json(), 'INFO: Данные получены успешно!\n'
        return None, f'INFO: ошибка status_code {response.status_code}\n'
    except requests.exceptions.ConnectionError as err:
        return None, f'INFO: ошибка {err}'
    except requests.exceptions.JSONDecodeError as err:
        return None, f'INFO: ошибка {err}'
    except requests.RequestException as err:
        return None, f'INFO: ошибка {err}'


def write_operations_data(filepath, data):
    with open(fr'transactions\{filepath}.json', 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=2)
        print(fr'Данные записаны успешно! Путь к файлу: transactions\{filepath}.json')
    return fr'transactions\{filepath}.json'


def get_operations_local(filepath):
    with open(filepath, 'r', encoding='utf-8') as fp:
        operations_all = json.load(fp)
    return operations_all


def get_operations_executed(operations_all):
    operations_executed = []
    for operation in operations_all:
        if 'state' in operation:
            if operation['state'] == "EXECUTED":
                operations_executed.append(operation)
    return operations_executed


def get_operations_from(operations_executed):
    operation_from = []
    for operation in operations_executed:
        if 'from' in operation:
            operation_from.append(operation)
    return operation_from


if __name__ == '__main__':
    OPERATIONS_URL = "https://www.jsonkeeper.com/b/VK9M"
    data, info = get_operations_url(OPERATIONS_URL)
    filepath = write_operations_data('transactions', data)
    operations_all = get_operations_local(filepath)
    print(operations_all)
