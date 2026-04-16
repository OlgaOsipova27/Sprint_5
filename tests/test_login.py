from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

import pytest
import locators

def wait_for_element(browser, locator, timeout=10):
    WebDriverWait(browser, timeout).until(expected_conditions.visibility_of_element_located(locator))

def click_element(browser, locator):
    browser.find_element(*locator).click()

def fill_input(browser, locator, text):
    element = browser.find_element(*locator)
    element.send_keys(text)

def perform_entry_setup(browser):
    wait_for_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    click_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    wait_for_element(browser, locators.BUTTON_NO_ACCOUNT)
    wait_for_element(browser, locators.INPUT_EMAIL)

#Login пользователя

def test_login_registred_user(browser, registered_email, registered_password):

    perform_entry_setup(browser)

    fill_input(browser, locators.INPUT_EMAIL, registered_email)
    fill_input(browser, locators.INPUT_PASSWORD, registered_password)

    click_element(browser, locators.BUTTON_ENTRY)

    wait_for_element(browser, locators.BUTTON_EXIT)

    avatar = browser.find_element(*locators.AVATAR)

    assert 'https://qa-desk.stand.praktikum-services.ru/' in browser.current_url
    assert 'User' in browser.find_element(*locators.NAME_USER).text
    assert avatar.is_displayed()

   




