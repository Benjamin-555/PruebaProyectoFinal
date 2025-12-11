import sys
import os

# Agrega la carpeta raíz al path para que Python encuentre utils y pages
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.browser import Browser
from pages.home_page import HomePage

def test_delete_product():
    driver = Browser.get_driver()

    home = HomePage(driver)
    home.open()

    home.click_first_delete()

    driver.quit()

