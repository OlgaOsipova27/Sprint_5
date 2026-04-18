import locators

from helpers.actions import click, fill_input
from helpers.waits import wait_visible


def perform_registration_setup(browser):
    wait_visible(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    click(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    wait_visible(browser, locators.BUTTON_NO_ACCOUNT)
    click(browser, locators.BUTTON_NO_ACCOUNT)
    wait_visible(browser, locators.INPUT_EMAIL)


def perform_entry_setup(browser):
    wait_visible(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    click(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)
    wait_visible(browser, locators.INPUT_EMAIL)


def create_new_user(browser, email, password):
    perform_registration_setup(browser)
    fill_input(browser, locators.INPUT_EMAIL, email)
    fill_input(browser, locators.INPUT_PASSWORD, password)
    fill_input(browser, locators.INPUT_RETURN_PASSWORD, password)
    click(browser, locators.BUTTON_CREATE_ACCOUNT)
    wait_visible(browser, locators.BUTTON_EXIT)


def input_registered_email(browser, email, password):
    fill_input(browser, locators.INPUT_EMAIL, email)
    fill_input(browser, locators.INPUT_PASSWORD, password)


def input_invalid_email(browser, email, password):
    fill_input(browser, locators.INPUT_EMAIL, email)
    fill_input(browser, locators.INPUT_PASSWORD, password)
    fill_input(browser, locators.INPUT_RETURN_PASSWORD, password)


def login_registered_user(browser, email, password):
    perform_entry_setup(browser)
    input_registered_email(browser, email, password)
    click(browser, locators.BUTTON_ENTRY)
    wait_visible(browser, locators.BUTTON_EXIT)


def create_ad(browser, description, ad_price):
    click(browser, locators.DROPDOWN_CATEGORY_AD)
    click(browser, locators.SELECT_CATEGORY_AUTO)

    click(browser, locators.DROPDOWN_CITY_AD)
    wait_visible(browser, locators.SELECT_CITY_SPB)
    click(browser, locators.SELECT_CITY_SPB)

    click(browser, locators.RADIOBUTTON_STATE_UNPUT)
    fill_input(browser, locators.DESCRIPTION_AD, description)
    fill_input(browser, locators.PRICE_AD, ad_price)
