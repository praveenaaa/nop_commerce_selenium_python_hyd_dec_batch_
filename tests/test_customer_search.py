import time

import config.config as config
from pages.login_page import LoginPage
from pages.customers_page import CustomersPage

def test_search_customer_by_email(driver):
    login_page = LoginPage(driver)
    customers_page = CustomersPage(driver)

    login_page.load()
    login_page.login(config.USERNAME, config.PASSWORD)

    customers_page.open_customers_page()
    customers_page.search_customer_by_email("admin@yourStore.com")

    emails = customers_page.get_customer_emails()
    time.sleep(10)
    assert "admin@yourStore.com" in emails
