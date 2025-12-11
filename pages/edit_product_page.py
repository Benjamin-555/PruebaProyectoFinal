from utils.waits import Waits

class EditProductPage:
    INPUT_NAME = 'input[name="itemName"]'
    INPUT_PRICE = 'input[name="price"]'
    INPUT_STOCK = 'input[name="quantityInStock"]'
    SUBMIT_BUTTON = 'input[type="submit"]'

    def __init__(self, driver):
        self.driver = driver

    def edit_product(self, name, price, stock):
        Waits.wait_for_element(self.driver, self.INPUT_NAME).clear()
        self.driver.find_element("css selector", self.INPUT_NAME).send_keys(name)

        price_field = self.driver.find_element("css selector", self.INPUT_PRICE)
        price_field.clear()
        price_field.send_keys(price)

        stock_field = self.driver.find_element("css selector", self.INPUT_STOCK)
        stock_field.clear()
        stock_field.send_keys(stock)

        self.driver.find_element("css selector", self.SUBMIT_BUTTON).click()
