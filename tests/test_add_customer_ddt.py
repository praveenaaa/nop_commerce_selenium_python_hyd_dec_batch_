import pytest
import config.config as config
from pages.login_page import LoginPage
from pages.customers_page import CustomersPage
from pages.add_customer_page import AddCustomerPage
from utils.excel_utils import get_customer_data
from utils.logger import get_logger

logger = get_logger()
test_data = get_customer_data("testdata/customers.xlsx", "Sheet1")

@pytest.mark.parametrize("data", test_data)
def test_add_customer_ddt(driver, data):
    logger.info(f"Adding customer: {data['email']}")

    login = LoginPage(driver)
    cust_page = CustomersPage(driver)
    add_page = AddCustomerPage(driver)

    login.load()
    login.login(config.USERNAME, config.PASSWORD)

    cust_page.open_customers_page()
    add_page.click_add_new()
    add_page.add_customer(
        data["email"],
        data["password"],
        data["firstname"],
        data["lastname"]
    )

    # assert "customers" in driver.current_url
    success_msg = add_page.get_success_message()
    assert "customer has been added successfully" in success_msg.lower()
