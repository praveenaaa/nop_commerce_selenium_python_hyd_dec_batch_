from selenium import webdriver
from selenium.webdriver.chrome.service import Service

def get_driver():
    options = webdriver.ChromeOptions()

    # Start browser maximized
    options.add_argument("--start-maximized")

    # 🔹 Reduce automation detection
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    # 🔹 Disable password & save popup
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)

    # 🔹 Remove webdriver property from navigator
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    driver.implicitly_wait(5)
    return driver
# from selenium import webdriver
#
# def get_driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     driver = webdriver.Chrome(options=options)
#     driver.implicitly_wait(5)
#     return driver
