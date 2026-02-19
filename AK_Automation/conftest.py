import pytest
from selenium import webdriver
import sys, os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
