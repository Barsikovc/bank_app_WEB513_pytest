from utils import utils


def test_01_get_operations_url(url_test):
    correct_url, wrong_url = url_test
    assert len(utils.get_operations_url(correct_url)[0]) > 0
    assert utils.get_operations_url(correct_url)[1] == 'INFO: Данные получены успешно!\n'
    assert utils.get_operations_url(wrong_url)[0] is None
    assert utils.get_operations_url(wrong_url)[1] == 'INFO: ошибка status_code 404\n'



