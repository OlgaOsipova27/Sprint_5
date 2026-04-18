from helpers.actions import click, fill_input
from helpers.waits import wait_visible
from helpers.flows import create_new_user, create_ad
from helpers.data_generator import (
    valid_email,
    valid_password,
    name_for_ad,
    description_for_ad,
    price,
)

import locators


def test_create_ad_unauth_user(browser):
    
    click(browser, locators.BUTTON_ADD_AD)
    wait_visible(browser, locators.MODAL_WINDOW)

    assert browser.find_element(*locators.HEADER_MODAL_WIND).is_displayed()

def test_create_ad_auth_user(browser):
    email = valid_email()
    password = valid_password()
    ad_name = name_for_ad()
    description = description_for_ad()
    ad_price = price()

    create_new_user(browser, email, password)

    click(browser, locators.BUTTON_ADD_AD)
    wait_visible(browser, locators.HEADER_NEW_AD)

    fill_input(browser, locators.INPUT_AD_NAME, ad_name)

    element = browser.find_element(*locators.INPUT_AD_NAME)
    browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    create_ad(browser, description, ad_price)

    click(browser, locators.BUTTON_PUBLISH)
    wait_visible(browser, locators.INPUT_FINDER)

    click(browser, locators.AVATAR)
    wait_visible(browser, locators.HEADER_MY_AD)

    headers = browser.find_elements(*locators.CARDS_MY_AD)
    for i in headers:
         assert i.text == name_for_ad
