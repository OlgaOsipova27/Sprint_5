import pytest
from selenium import webdriver
from config import URL_MAIN_PAGE

@pytest.fixture
def browser():

    driver = webdriver.Chrome()
    driver.get(URL_MAIN_PAGE)
    yield driver
    driver.quit()







