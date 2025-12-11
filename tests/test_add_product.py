import sys
import os

# Agrega la carpeta raíz al path para que Python encuentre utils y pages
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.browser import Browser
from pages.home_page import HomePage
from pages.add_product_page import AddProductPage

def test_add_product():
    driver = Browser.get_driver()

    home = HomePage(driver)
    home.open()
    home.go_to_add_product()

    add = AddProductPage(driver)
    add.add_product(
        "100",
        "Mouse Gamer Selenium",
        "C:/imagenes/mouse.jpg",
        "450",
        "30",
        "Producto agregado con Selenium"
    )

    assert len(home.get_cards()) > 0
    driver.quit()
