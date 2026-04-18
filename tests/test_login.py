from helpers.flows import login_registered_user
from helpers.testing_data import REGISTERED_EMAIL, REGISTERED_PASSWORD
from config import URL_MAIN_PAGE

import locators


def test_registered_user_main_page_url_after_login(browser):
    login_registered_user(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    assert URL_MAIN_PAGE in browser.current_url


def test_registered_user_name_is_displayed_after_login(browser):
    login_registered_user(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    assert 'User' in browser.find_element(*locators.NAME_USER).text


def test_registered_user_avatar_is_displayed_after_login(browser):
    login_registered_user(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    assert browser.find_element(*locators.AVATAR).is_displayed()
    