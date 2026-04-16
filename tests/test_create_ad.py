from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

import pytest
import locators

def wait_for_element(browser, locator, timeout=10):
    WebDriverWait(browser, timeout).until(expected_conditions.element_to_be_clickable(locator))

def click_element(browser, locator):
    browser.find_element(*locator).click()

def fill_input(browser, locator, text):
    element = browser.find_element(*locator)
    element.send_keys(text)

def perform_registration_setup(browser, valid_email, valid_password):
    wait_for_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    click_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    wait_for_element(browser, locators.BUTTON_NO_ACCOUNT)
    click_element(browser, locators.BUTTON_NO_ACCOUNT)
    wait_for_element(browser, locators.INPUT_EMAIL)
    fill_input(browser, locators.INPUT_EMAIL, valid_email)
    fill_input(browser, locators.INPUT_PASSWORD, valid_password)
    fill_input(browser, locators.INPUT_RETURN_PASSWORD, valid_password)
    click_element(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_for_element(browser, locators.BUTTON_EXIT)

def test_create_ad_unauth_user(browser):

    click_element(browser, locators.BUTTON_ADD_AD)
    wait_for_element(browser, locators.MODAL_WINDOW)

    assert 'Чтобы разместить объявление, авторизуйтесь' in browser.find_element(*locators.HEADER_MODAL_WIND).text

def test_create_ad_auth_user(browser, valid_email, valid_password, name_for_ad, desccription_for_ad, price):
    
    perform_registration_setup(browser, valid_email, valid_password)
    click_element(browser, locators.BUTTON_ADD_AD)
    wait_for_element(browser, locators.HEADER_NEW_AD)

    fill_input(browser, locators.INPUT_AD_NAME, name_for_ad)

    element = browser.find_element(*locators.INPUT_AD_NAME)
    browser.execute_script("arguments[0].scrollIntoView();", element) 

    click_element(browser, locators.DROPDOWN_CATEGORY_AD)
    click_element(browser, locators.SELECT_CATEGORY_AUTO)

    click_element(browser, locators.DROPDOWN_CITY_AD)
    wait_for_element(browser, locators.SELECT_CITY_SPB)
    click_element(browser, locators.SELECT_CITY_SPB)
    click_element(browser, locators.RADIOBUTTON_STATE_UNPUT)

    fill_input(browser, locators.DESCRIPTION_AD, desccription_for_ad)
    fill_input(browser, locators.PRICE_AD, price)

    click_element(browser, locators.BUTTON_PUBLISH)

    
    wait_for_element(browser, locators.INPUT_FINDER)

    click_element(browser, locators.AVATAR)

    wait_for_element(browser, locators.HEADER_MY_AD)

    headers = browser.find_elements(*locators.CARDS_MY_AD)
    for i in headers:
         assert i.text == name_for_ad
    