import sys
import os

# Agrega la carpeta raíz al path para que Python encuentre utils y pages
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.browser import Browser
from pages.home_page import HomePage
from pages.edit_product_page import EditProductPage

def test_edit_product():
    driver = Browser.get_driver()
    home = HomePage(driver)
    home.open()

    home.click_first_edit()

    edit = EditProductPage(driver)
    edit.edit_product(
        "Producto Editado Selenium",
        "2000",
        "50"
    )

    driver.quit()
