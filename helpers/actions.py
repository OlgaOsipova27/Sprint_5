import locators

def click(browser, locator):
    browser.find_element(*locator).click()

def fill_input(browser, locator, text):
    element = browser.find_element(*locator)
    element.send_keys(text)