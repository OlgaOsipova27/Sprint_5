import random
import string

def valid_email():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"user{username}@test.com"


def valid_password():
     return ''.join(random.choices(string.ascii_letters + string.digits, k=12))


def invalid_email():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{username}"


def name_for_ad():
    do = ['Куплю', 'Продам', 'Отдам']
    item = ['машину', 'мотоцикл', 'шины', 'колеса', 'запчасти']
    return f'{random.choice(do)} {random.choice(item)}'


def description_for_ad():
    return 'Это тестовое описание объявления'


def price():
    return f'{random.randint(1,9999)}'