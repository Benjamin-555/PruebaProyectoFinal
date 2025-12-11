from utils.config import BASE_URL
from utils.waits import Waits

class HomePage:
    NAV_ADD = 'a.nav-link[href="/add"]'
    CARD = '.card'
    CARD_EDIT_BUTTON = 'a.btn.btn-warning'
    CARD_DELETE_BUTTON = 'a.btn.btn-danger'

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(BASE_URL)

    def go_to_add_product(self):
        Waits.wait_clickable(self.driver, self.NAV_ADD).click()

    def get_cards(self):
        return self.driver.find_elements("css selector", self.CARD)

    def click_first_edit(self):
        Waits.wait_clickable(self.driver, self.CARD_EDIT_BUTTON).click()

    def click_first_delete(self):
        Waits.wait_clickable(self.driver, self.CARD_DELETE_BUTTON).click()
