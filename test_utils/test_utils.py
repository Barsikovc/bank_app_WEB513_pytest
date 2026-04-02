from utils import utils


def test_01_get_operations_url(url_test):
    correct_url, wrong_url = url_test
    assert len(utils.get_operations_url(correct_url)[0]) > 0
    assert utils.get_operations_url(correct_url)[1] == 'INFO: Данные получены успешно!\n'
    assert utils.get_operations_url(wrong_url)[0] is None
    assert utils.get_operations_url(wrong_url)[1] == 'INFO: ошибка status_code 404\n'


def test_02_write_operations_data(data_to_test_01):
    assert utils.write_operations_data('transactions_test', data_to_test_01) == r'transactions\transactions_test.json'


def test_03_get_operations_local():
    assert len(utils.get_operations_local(r'transactions\transactions_test.json')) > 0
    assert utils.get_operations_local(r'transactions\transactions_test.json')[0]['id'] == 441945886


def test_04_get_operations_executed(data_to_test_01, data_to_test_02):
    assert len(utils.get_operations_executed(data_to_test_01)) == 4
    assert len(utils.get_operations_executed(data_to_test_02)) == 3


def test_05_get_operations_from(data_to_test_01, data_to_test_02):
    assert len(utils.get_operations_from(data_to_test_01)) == 4
    assert len(utils.get_operations_from(data_to_test_02)) == 3


def test_06_get_operations_last_num(data_to_test_01):
    assert len(utils.get_operations_last_num(data_to_test_01, 2, '1')) == 2
    assert utils.get_operations_last_num(data_to_test_01, 2, '1')[0]['date'] == '2018-03-23T10:45:06.972075'
    assert utils.get_operations_last_num(data_to_test_01, 2, '2')[0]['date'] == '2019-08-26T10:50:58.294041'


def test_07_get_operations_formatted(data_to_test_01):
    data_to_format = utils.get_operations_from(data_to_test_01)
    assert utils.get_operations_formatted(data_to_format)[0] == """26.08.2019 - 10:50:58
Перевод организации
Maestro 1596 83**  **** 5199->Счет **9589
31957.58 руб.
"""
