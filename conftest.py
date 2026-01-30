import pytest
from utils.driver_factory import get_driver
from utils.screenshot import take_screenshot

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs["driver"]
        path = take_screenshot(driver, item.name)
        print(f"Screenshot saved at {path}")
