from helpers.actions import click
from helpers.waits import wait_visible
from helpers.flows import login_registered_user
from helpers.testing_data import REGISTERED_EMAIL, REGISTERED_PASSWORD

import locators


def test_logout_registered_user_entry_button_displayed(browser):
    login_registered_user(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    click(browser, locators.BUTTON_EXIT)
    wait_visible(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)

    assert browser.find_element(*locators.BUTTON_ENTRY_AND_REGISTRATION).is_displayed()


def test_logout_registered_user_username_invisible(browser):
    login_registered_user(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    click(browser, locators.BUTTON_EXIT)
    wait_visible(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)

    name = browser.find_elements(*locators.NAME_USER)
    assert len(name) == 0


def test_logout_registered_user_avatar_invisible(browser):
    login_registered_user(browser, REGISTERED_EMAIL, REGISTERED_PASSWORD)

    click(browser, locators.BUTTON_EXIT)
    wait_visible(browser, locators.BUTTON_ENTRY_AND_REGISTRATION)

    avatar = browser.find_elements(*locators.AVATAR)
    assert len(avatar) == 0
