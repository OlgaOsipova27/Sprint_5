import pytest
import random
import string

from selenium import webdriver

@pytest.fixture
def browser():

    driver = webdriver.Chrome()
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
    yield driver
    driver.quit()

@pytest.fixture()
def valid_email():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"user{username}@test.com"

@pytest.fixture()
def valid_password():
     return ''.join(random.choices(string.ascii_letters + string.digits, k=12))

@pytest.fixture()
def invalid_email():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{username}"

@pytest.fixture()
def registered_email():
     return 'osipova_32_5@ya.ru'

@pytest.fixture()
def registered_password():
     return 'osipova123321!'

@pytest.fixture()
def name_for_ad():
    do = ['Куплю', 'Продам', 'Отдам']
    item = ['машину', 'мотоцикл', 'шины', 'колеса', 'запчасти']
    return f'{random.choice(do)} {random.choice(item)}'

@pytest.fixture()
def desccription_for_ad():
    return 'Это тестовое описание объявления'

@pytest.fixture()
def price():
    return f'{random.randint(1,9999)}'

