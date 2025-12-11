import sys
import os

# Agrega la carpeta raíz al path para que Python encuentre utils y pages
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.browser import Browser
from pages.home_page import HomePage

def test_read_products():
    driver = Browser.get_driver()

    home = HomePage(driver)
    home.open()

    cards = home.get_cards()
    assert cards is not None

    driver.quit()
