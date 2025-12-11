from utils.waits import Waits

class AddProductPage:
    INPUT_CODE = 'input[name="code"]'
    INPUT_NAME = 'input[name="itemName"]'
    INPUT_PHOTO = 'input[name="itemPhoto"]'
    INPUT_PRICE = 'input[name="price"]'
    INPUT_STOCK = 'input[name="quantityInStock"]'
    INPUT_DESCRIPTION = 'input[name="description"]'
    SUBMIT_BUTTON = 'input[type="submit"]'

    def __init__(self, driver):
        self.driver = driver

    def add_product(self, code, name, photo, price, stock, description):
        Waits.wait_for_element(self.driver, self.INPUT_CODE).send_keys(code)
        self.driver.find_element("css selector", self.INPUT_NAME).send_keys(name)
        self.driver.find_element("css selector", self.INPUT_PHOTO).send_keys(photo)
        self.driver.find_element("css selector", self.INPUT_PRICE).send_keys(price)
        self.driver.find_element("css selector", self.INPUT_STOCK).send_keys(stock)
        self.driver.find_element("css selector", self.INPUT_DESCRIPTION).send_keys(description)
        self.driver.find_element("css selector", self.SUBMIT_BUTTON).click()
