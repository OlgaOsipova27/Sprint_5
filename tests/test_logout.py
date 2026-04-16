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

def perform_entry_setup(browser, registered_email, registered_password):
    
    wait_for_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    click_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    wait_for_element(browser, locators.INPUT_EMAIL)
    fill_input(browser, locators.INPUT_EMAIL, registered_email)
    fill_input(browser, locators.INPUT_PASSWORD, registered_password)
    click_element(browser, locators.BUTTON_ENTRY)
    wait_for_element(browser, locators.BUTTON_EXIT)
    

#Logout пользователя

def test_logout_registred_user(browser, registered_email, registered_password):

    perform_entry_setup(browser,registered_email, registered_password)

    click_element(browser, locators.BUTTON_EXIT)
    wait_for_element(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)

    avatar = browser.find_elements(*locators.AVATAR)
    name = browser.find_elements(*locators.NAME_USER)
    button_entry_reg = browser.find_element(*locators.BUTTON_ENTRY_AND_REGISTRATION)

    assert button_entry_reg.is_displayed()
    assert len(name)==0
    assert len(avatar)==0






