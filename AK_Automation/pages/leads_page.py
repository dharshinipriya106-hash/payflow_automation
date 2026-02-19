from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LeadsPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    new_event_btn = (By.XPATH, "//button[contains(.,'New Event')]")

    name = (By.NAME, "name")
    phone = (By.NAME, "phone")
    email = (By.NAME, "email")
    step1_submit = (By.XPATH, "//button[contains(.,'Next') or contains(.,'Submit')]")

    # Step 2 (Event Details)
    event_type = (By.XPATH, "//input[contains(@placeholder,'Event Type')]")
    quoted_amount = (By.XPATH, "//input[contains(@placeholder,'Quoted amount')]")
    location = (By.XPATH, "//input[contains(@placeholder,'Location')]")
    create_lead_btn = (By.XPATH, "//button[contains(.,'Create Lead')]")

    def click_new_event(self):
        self.wait.until(EC.element_to_be_clickable(self.new_event_btn)).click()

    def fill_step1(self, name, phone, email):
        self.wait.until(EC.visibility_of_element_located(self.name)).send_keys(name)
        self.driver.find_element(*self.phone).send_keys(phone)
        self.driver.find_element(*self.email).send_keys(email)
        self.driver.find_element(*self.step1_submit).click()

    def fill_step2(self, event_type, amount, location):
        self.wait.until(EC.visibility_of_element_located(self.event_type)).send_keys(event_type)
        self.driver.find_element(*self.quoted_amount).send_keys(amount)
        self.driver.find_element(*self.location).send_keys(location)
        self.driver.find_element(*self.create_lead_btn).click()
