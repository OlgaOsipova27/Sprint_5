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

def perform_registration_setup(browser):
    wait_for_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    click_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    wait_for_element(browser, locators.BUTTON_NO_ACCOUNT)
    click_element(browser, locators.BUTTON_NO_ACCOUNT)
    wait_for_element(browser, locators.INPUT_EMAIL)

# Регистрация пользователя

def test_registration_with_valid_data(browser, valid_email, valid_password): 

    perform_registration_setup(browser)
    fill_input(browser, locators.INPUT_EMAIL, valid_email)
    fill_input(browser, locators.INPUT_PASSWORD, valid_password)
    fill_input(browser, locators.INPUT_RETURN_PASSWORD, valid_password)

    click_element(browser, locators.BUTTON_CREATE_ACCOUNT)

    wait_for_element(browser, locators.BUTTON_EXIT)

    avatar = browser.find_element(*locators.AVATAR)

    assert 'https://qa-desk.stand.praktikum-services.ru/' in browser.current_url
    assert 'User' in browser.find_element(*locators.NAME_USER).text
    assert avatar.is_displayed()

 

#Регистрация пользователя c email не по маске  *******@*******.***

def test_registration_with_invalid_email(browser, invalid_email, valid_password):
    
    perform_registration_setup(browser)

    fill_input(browser, locators.INPUT_EMAIL, invalid_email)
    fill_input(browser, locators.INPUT_PASSWORD, valid_password)
    fill_input(browser, locators.INPUT_RETURN_PASSWORD, valid_password)

    click_element(browser, locators.BUTTON_CREATE_ACCOUNT)

    wait_for_element(browser, locators.REGISTRATION_ERROR_TEXT)


    assert browser.find_element(*locators.REGISTRATION_ERROR_TEXT).text == 'Ошибка'
    
    border = browser.find_elements(*locators.BORDER_INPUT_ELEMENT)
    for element in border:
       class_element = element.get_attribute('class')
       assert 'input_inputError__fLUP9' in class_element

 

#Регистрация уже существующего пользователя

def test_registration_with_registred_email(browser, registered_email, registered_password):
    
    perform_registration_setup(browser)

    fill_input(browser, locators.INPUT_EMAIL, registered_email)
    fill_input(browser, locators.INPUT_PASSWORD, registered_password)
    fill_input(browser, locators.INPUT_RETURN_PASSWORD, registered_password)

    click_element(browser, locators.BUTTON_CREATE_ACCOUNT)

    wait_for_element(browser, locators.REGISTRATION_ERROR_TEXT)

    assert browser.find_element(*locators.REGISTRATION_ERROR_TEXT).text == 'Ошибка'
    
    border = browser.find_elements(*locators.BORDER_INPUT_ELEMENT)
    for element in border:
       class_element = element.get_attribute('class')
       assert 'input_inputError__fLUP9' in class_element

