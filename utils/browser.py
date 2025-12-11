# utils/browser.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

class Browser:
    @staticmethod
    def get_driver():
        options = Options()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")

        # Instala y utiliza automáticamente el chromedriver correcto
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        return driver

    @staticmethod
    def screenshot(driver, name):
        os.makedirs("screenshots", exist_ok=True)
        driver.save_screenshot(f"screenshots/{name}.png")
