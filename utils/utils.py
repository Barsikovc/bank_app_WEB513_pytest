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


def get_operations_last_num(operations, operations_num=5, order='1'):
    if order == '1':
        param = False
    else:
        param = True
    operations_sort = sorted(operations, key=lambda operation: operation['date'], reverse=param)
    operations_last_num = operations_sort[:operations_num]
    return operations_last_num


def get_operations_formatted(operations_last_num):
    operations_formatted = []
    for operation in operations_last_num:
        date = datetime.strptime(operation['date'], "%Y-%m-%dT%H:%M:%S.%f").strftime('%d.%m.%Y - %H:%M:%S')
        description = operation['description']
        payer = operation['from'].split()
        payment_type = payer.pop(-1)
        if payer[0] == 'Счет':
            payment_type = f'**{payment_type[-4:]}'
        else:
            payment_type = f'{payment_type[:4]} {payment_type[4:6]}**  **** {payment_type[-4:]}'
        payer = ' '.join(payer)
        recipient = f'{operation['to'].split()[0]} **{operation['to'][-4:]}'
        operation_amount = f'{operation['operationAmount']['amount']} {operation['operationAmount']['currency']['name']}'
        operations_formatted.append(
            f'{date}\n{description}\n{payer} {payment_type}->{recipient}\n{operation_amount}\n'
        )
    return operations_formatted


if __name__ == '__main__':
    OPERATIONS_URL = "https://www.jsonkeeper.com/b/VK9M"
    data, info = get_operations_url(OPERATIONS_URL)
    local_file_path = write_operations_data('transactions', data)
    # local_file_path = fr'transactions\transactions.json'
    operations_all = get_operations_local(local_file_path)
    operations_executed = get_operations_executed(operations_all)
    operations_from = get_operations_from(operations_executed)
    print(len(operations_all))
    print(len(operations_executed))
    print(len(operations_from))
    operations_last_num = get_operations_last_num(operations_from, 5, '2')
    print(operations_last_num)
    print(' '.join(get_operations_formatted(operations_last_num)))
