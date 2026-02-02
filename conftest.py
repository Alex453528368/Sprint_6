import pytest
from selenium import webdriver
from helps.data import Urls


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.get(Urls.QA_SCOOTER_URL)
    yield driver
    driver.quit()


def pytest_make_parametrize_id(val):
    return repr(val)
