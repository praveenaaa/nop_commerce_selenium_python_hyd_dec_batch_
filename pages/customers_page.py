import time

from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils

class CustomersPage:
    MENU_CUSTOMERS = (By.XPATH, "//p[contains(text(),'Customers')]/ancestor::a")
    SUBMENU_CUSTOMERS = (By.XPATH, "//a[@href='/Admin/Customer/List']")
    SEARCH_EMAIL = (By.ID, "SearchEmail")
    SEARCH_BTN = (By.ID, "search-customers")
    RESULT_EMAILS = (By.XPATH, "//*[@id='customers-grid']/tbody/tr/td[2]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    def open_customers_page(self):
        self.wait.wait_and_click(self.MENU_CUSTOMERS)
        self.wait.wait_and_click(self.SUBMENU_CUSTOMERS)

    def search_customer_by_email(self, email):
        self.wait.wait_for_element(self.SEARCH_EMAIL).clear()
        self.driver.find_element(*self.SEARCH_EMAIL).send_keys(email)
        self.wait.wait_and_click(self.SEARCH_BTN)
        time.sleep(10)

    def get_customer_emails(self):
        self.wait.wait_for_element(self.RESULT_EMAILS)
        emails = self.driver.find_elements(*self.RESULT_EMAILS)
        return [e.text for e in emails]
