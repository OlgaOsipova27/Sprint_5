import locators

from helpers.actions import click
from helpers.waits import wait_visible
from helpers.flows import perform_registration_setup, input_invalid_email
from helpers.data_generator import valid_email, valid_password, invalid_email
from helpers.testing_data import REGISTERED_EMAIL, REGISTERED_PASSWORD
from config import URL_MAIN_PAGE


def test_registration_with_valid_data_avatar_displated(browser):
    email = valid_email()
    password = valid_password()

    perform_registration_setup(browser)
    input_invalid_email(browser, email, password)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.BUTTON_EXIT)

    avatar = browser.find_element(*locators.AVATAR)

    assert avatar.is_displayed()


def test_registration_with_valid_data_username_visible(browser):
    email = valid_email()
    password = valid_password()

    perform_registration_setup(browser)
    input_invalid_email(browser, email, password)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.BUTTON_EXIT)

    assert 'User' in browser.find_element(*locators.NAME_USER).text


def test_registration_with_valid_data_open_main_page(browser):
    email = valid_email()
    password = valid_password()

    perform_registration_setup(browser)
    input_invalid_email(browser, email, password)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.BUTTON_EXIT)

    assert  URL_MAIN_PAGE in browser.current_url


def test_registration_with_invalid_email_shows_error_text(browser):
    email = invalid_email()
    password = valid_password()

    perform_registration_setup(browser)
    input_invalid_email(browser, email, password)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.REGISTRATION_ERROR_TEXT)

    assert browser.find_element(*locators.REGISTRATION_ERROR_TEXT).text == 'Ошибка'


def test_registration_with_invalid_email_marks_inputs_as_error(browser):
    email = invalid_email()
    password = valid_password()

    perform_registration_setup(browser)
    input_invalid_email(browser, email, password)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.REGISTRATION_ERROR_TEXT)

    border = browser.find_elements(*locators.BORDER_INPUT_ELEMENT)
    for element in border:
        assert 'input_inputError__fLUP9' in element.get_attribute('class')


def test_registration_with_registered_email_shows_error_text(browser):
    perform_registration_setup(browser)
    input_invalid_email(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.REGISTRATION_ERROR_TEXT)

    assert browser.find_element(*locators.REGISTRATION_ERROR_TEXT).text == 'Ошибка'

def test_registration_with_registered_email_marks_inputs_as_error(browser):
    perform_registration_setup(browser)
    input_invalid_email(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.REGISTRATION_ERROR_TEXT)

    border = browser.find_elements(*locators.BORDER_INPUT_ELEMENT)
    for element in border:
       class_element = element.get_attribute('class')
       assert 'input_inputError__fLUP9' in class_element