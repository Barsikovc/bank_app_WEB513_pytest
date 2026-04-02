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


if __name__ == '__main__':
    OPERATIONS_URL = "https://www.jsonkeeper.com/b/VK9M"
    data, info = get_operations_url(OPERATIONS_URL)
