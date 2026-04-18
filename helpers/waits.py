from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions 

def wait_visible(browser, locator, timeout=10):
    return WebDriverWait(browser, timeout).until(expected_conditions.visibility_of_element_located(locator))


def wait_clickable(browser, locator, timeout=10):
    return WebDriverWait(browser, timeout).until(expected_conditions.element_to_be_clickable(locator))
