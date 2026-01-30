from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils

class AddCustomerPage:
    ADD_NEW_BTN = (By.CSS_SELECTOR, "a.btn-primary")
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    FIRSTNAME = (By.ID, "FirstName")
    LASTNAME = (By.ID, "LastName")
    GENDER_MALE = (By.ID, "Gender_Male")
    SAVE_BTN = (By.NAME, "save")
    SUCCESS_ALERT = (By.CSS_SELECTOR, ".alert-success")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    def click_add_new(self):
        self.wait.wait_and_click(self.ADD_NEW_BTN)

    def add_customer(self, email, password, firstname, lastname):
        self.wait.wait_for_element(self.EMAIL).send_keys(email)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.FIRSTNAME).send_keys(firstname)
        self.driver.find_element(*self.LASTNAME).send_keys(lastname)
        self.driver.find_element(*self.GENDER_MALE).click()
        self.wait.wait_and_click(self.SAVE_BTN)
    def get_success_message(self):
        return self.wait.wait_for_element(self.SUCCESS_ALERT).text


