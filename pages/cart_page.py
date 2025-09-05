from selenium.webdriver.common.by import By
from base.base_page import BasePage

class CartPage(BasePage):
    # Cart page locators 
    CART_BUTTON = (By.XPATH, "//a[@href='/view_cart']")
    SUBSCRIPTION_TEXT = (By.XPATH, "//h2[contains(text(),'Subscription')]")
    SUBSCRIPTION_INPUT = (By.ID, "susbscribe_email")  
    SUBSCRIPTION_BUTTON = (By.ID, "subscribe")         
    SUBSCRIPTION_SUCCESS = (By.XPATH, '//*[@id="footer"]/div[1]/div/div/div[1]')
    CART_PRODUCTS = (By.XPATH, "//table[@id='cart_info_table']//tr[@id and contains(@id,'product')]")  # Updated locator

    CONTINUE_SHOPPING_BUTTON = (By.XPATH, "//button[text()='Continue Shopping']")
    VIEW_CART_BUTTON = (By.XPATH, "//u[text()='View Cart']")
    CART_VISIBLE = (By.XPATH, "//section[@id='cart_items']")
    PROCEED_TO_CHECKOUT = (By.XPATH, "//a[text()='Proceed To Checkout']")
    REGISTER_LOGIN_BTN = (By.XPATH, "//u[text()='Register / Login']")
    REMOVE_PRODUCT_BTN = (By.XPATH, '//*[@id="product-1"]/td[6]/a/i')
    EMPTY_CART_MSG = (By.XPATH, '//*[@id="empty_cart"]/p')
    CART_PRODUCT_LIST = (By.CSS_SELECTOR, ".cart_info .cart_product")
    CARTPRODUCT_LIST = (By.XPATH, "//tr[contains(@id,'product-')]")
    # ===== Methods =====
    def click_cart(self):
        self.click_operation(self.CART_BUTTON)

    def scroll_to_subscription(self):
        self.scroll_by(0, 1000)  

    def is_subscription_visible(self):
        return self.is_visible(self.SUBSCRIPTION_TEXT)

    def enter_subscription_email(self, email):
        self.enter_text(self.SUBSCRIPTION_INPUT, email)
        self.click_operation(self.SUBSCRIPTION_BUTTON)

    def is_subscription_success_visible(self):
        return self.is_visible(self.SUBSCRIPTION_SUCCESS)
    
    def click_continue_shopping(self):
        self.click_operation(self.CONTINUE_SHOPPING_BUTTON)

    def click_view_cart(self):
        self.click_operation(self.VIEW_CART_BUTTON)

    def get_cart_products_count(self):
        # Refresh the list every time to avoid stale element
        products = self.finf_multiple_web_elements(self.CART_PRODUCTS)
        return len(products)
    
    def get_cart_products_details(self):
        """
        Returns a list of dictionaries with product details:
        [{'name': '...', 'price': '...', 'quantity': '...', 'total': '...'}, ...]
        """
        products = self.finf_multiple_web_elements(self.CART_PRODUCTS)
        details_list = []

        for product in products:
            name = product.find_element(By.XPATH, ".//td[@class='cart_description']/h4/a").text.strip()
            price = product.find_element(By.XPATH, ".//td[@class='cart_price']/p").text.strip()
            quantity = product.find_element(By.XPATH, ".//td[@class='cart_quantity']/button").text.strip()
            total = product.find_element(By.XPATH, ".//td[@class='cart_total']/p").text.strip()
            
            details_list.append({
                "name": name,
                "price": price,
                "quantity": quantity,
                "total": total
            })

        return details_list
    
    def get_product_quantity(self, product_name):
        products = self.finf_multiple_web_elements(self.CART_PRODUCTS)
        for product in products:
            name = product.find_element(By.XPATH, ".//td[@class='cart_description']/h4/a").text.strip()
            if name == product_name:
                quantity = product.find_element(By.XPATH, ".//td[@class='cart_quantity']/button").text.strip()
                return int(quantity)
        return 0
    
    def is_cart_visible(self):
        return self.is_visible(self.CART_VISIBLE)

    def click_proceed_to_checkout(self):
        self.click_operation(self.PROCEED_TO_CHECKOUT)

    def click_register_login(self):
        self.click_operation(self.REGISTER_LOGIN_BTN)
    
    def remove_product(self):
        self.click_operation(self.REMOVE_PRODUCT_BTN)

    def is_cart_empty(self):
        return self.is_visible(self.EMPTY_CART_MSG)    
    
    

    def are_products_visible_in_cart(self):
        """Check if any products are currently visible in the cart"""
        try:
            products = self.finf_multiple_web_elements(self.CART_PRODUCT_LIST)
            return len(products) > 0
        except:
            return False

    def remove_all_products_from_cart(self):
        """Remove all products currently in the cart"""
        try:
            remove_buttons = self.finf_multiple_web_elements(self.REMOVE_PRODUCT_BTN)
            for btn in remove_buttons:
                try:
                    self.actions.move_to_element(btn).click().perform()
                    print("Removed a product from cart")
                except:
                    print("Could not remove a product")
        except:
            print("No products to remove in cart")

    def is_cart_empty_message_visible(self):
        """Verify 'Cart is empty! Click here to buy products.' message"""
        return self.is_visible(self.EMPTY_CART_MSG)
    
    def is_product_in_cart(self):
        products = self.finf_multiple_web_elements(self.CART_PRODUCT_LIST)
        return len(products) > 0
