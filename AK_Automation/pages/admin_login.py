from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import ADMIN_URL, ADMIN_USERNAME, ADMIN_PASSWORD

class AdminLoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # Locators (update if needed)
    admin_radio = (By.XPATH, "//input[@type='radio' and (contains(@value,'admin') or contains(@id,'admin'))] | //label[contains(.,'Admin')]")
    username = (By.XPATH, "//input[@type='text' or @type='email']")
    password = (By.XPATH, "//input[@type='password']")
    login_btn = (By.XPATH, "//button[@type='submit' or contains(.,'Login') or contains(.,'Sign in')]")

    def open(self):
        self.driver.get(ADMIN_URL)

    def select_admin(self):
        # If label clickable
        self.wait.until(EC.element_to_be_clickable(self.admin_radio)).click()

    def login_as_admin(self):
        self.open()

        # 1) Select Admin radio
        self.select_admin()

        # 2) Enter credentials
        self.wait.until(EC.visibility_of_element_located(self.username)).send_keys(ADMIN_USERNAME)
        self.driver.find_element(*self.password).send_keys(ADMIN_PASSWORD)

        # 3) Login
        self.driver.find_element(*self.login_btn).click()
