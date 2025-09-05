from selenium.webdriver.common.by import By
from base.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductDetailPage(BasePage):
    PRODUCT_NAME = (By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/h2/a/span')
    CATEGORY = (By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[1]')
    PRICE = (By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/span/span')
    AVAILABILITY = (By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[2]')
    CONDITION = (By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[3]')
    BRAND = (By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[4]')
    QUANTITY_INPUT = (By.ID, "quantity")  
    ADD_TO_CART_BUTTON = (By.XPATH, '/html/body/section/div/div/div[2]/div[2]/div[2]/div/span/button')
    CONTINUE_SHOPPING_BUTTON = (By.XPATH, "//button[text()='Continue Shopping']")
    VIEW_CART_BUTTON = (By.XPATH, "//u[text()='View Cart']")


    def is_product_details_visible(self):
        elements = [
            ("PRODUCT_NAME", self.PRODUCT_NAME),
            ("CATEGORY", self.CATEGORY),
            ("PRICE", self.PRICE),
            ("AVAILABILITY", self.AVAILABILITY),
            ("CONDITION", self.CONDITION),
            ("BRAND", self.BRAND)
        ]
        results = []
        for name, locator in elements:
            try:
                WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
                print(f"{name} visible: True")
                results.append(True)
            except:
                print(f"{name} visible: False")
                results.append(False)
        return all(results)
    
    def set_quantity(self, qty):
        element = self.find_web_element(self.QUANTITY_INPUT)
        element.clear()
        element.send_keys(str(qty))

    def click_add_to_cart(self):
        self.click_operation(self.ADD_TO_CART_BUTTON)

    def click_view_cart(self):
        self.click_operation(self.VIEW_CART_BUTTON)
