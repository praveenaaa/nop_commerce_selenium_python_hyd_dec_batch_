import time

from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils
import config.config as config

class LoginPage:
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button.login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver, config.TIMEOUT)

    def load(self):
        self.driver.get(config.BASE_URL)

    def login(self, username, password):
        self.wait.wait_for_element(self.EMAIL).clear()
        self.driver.find_element(*self.EMAIL).send_keys(username)
        # *self.EMAIL * for tuple unpacking * = tuple unpacking
        # Used because Selenium wants (By, locator) separately, not as one tuple.
        self.wait.wait_for_element(self.PASSWORD).clear()
        self.driver.find_element(*self.PASSWORD).send_keys(password)

        self.wait.wait_and_click(self.LOGIN_BTN)
        time.sleep(10)
