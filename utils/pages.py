from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    URL = "https://www.saucedemo.com/"
    USER = (By.ID, 'user-name')
    PASS = (By.ID, 'password')
    BTN = (By.ID, 'login-button')
def __init__(self, driver):
    self.driver = driver

def load(self):
    self.driver.get(self.URL)

def login(self, username, password):
    WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.USER)).send_keys(username)
    self.driver.find_element(*self.PASS).send_keys(password)
    self.driver.find_element(*self.BTN).click()

class InventoryPage:
    TITLE = (By.CLASS_NAME, 'title')
    ITEMS = (By.CLASS_NAME, 'inventory_item')
    FIRST_NAME = (By.CSS_SELECTOR, '.inventory_item_name')
    FIRST_PRICE = (By.CSS_SELECTOR, '.inventory_item_price')
    MENU = (By.ID, 'react-burger-menu-btn')
    CART_BADGE = (By.CLASS_NAME, 'shopping_cart_badge')
    CART_BTN = (By.CLASS_NAME, 'shopping_cart_link')
    ADD_FIRST_BTN = (By.CSS_SELECTOR, '.inventory_list .inventory_item:first-child button')

def __init__(self, driver):
    self.driver = driver
    self.wait = WebDriverWait(driver, 10)


def title_text(self):
    return self.wait.until(EC.visibility_of_element_located(self.TITLE)).text


def has_products(self):
    return len(self.driver.find_elements(*self.ITEMS)) > 0


def first_product_info(self):
    name = self.driver.find_element(*self.FIRST_NAME).text
    price = self.driver.find_element(*self.FIRST_PRICE).text
    return name, price


def add_first_product(self):
    self.wait.until(EC.element_to_be_clickable(self.ADD_FIRST_BTN)).click()


def cart_count(self):
    elems = self.driver.find_elements(*self.CART_BADGE)
    return int(elems[0].text) if elems else 0


def go_to_cart(self):
    self.driver.find_element(*self.CART_BTN).click()


class CartPage:
    CART_ITEMS = (By.CLASS_NAME, 'cart_item')
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


def has_item(self):
    return len(self.wait.until(EC.presence_of_all_elements_located(self.CART_ITEMS))) > 0