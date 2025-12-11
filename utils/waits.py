from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Waits:

    @staticmethod
    def wait_for_element(driver, selector, timeout=10):
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(("css selector", selector))
        )

    @staticmethod
    def wait_clickable(driver, selector, timeout=10):
        return WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable(("css selector", selector))
        )
