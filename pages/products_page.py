from selenium.webdriver.common.by import By
from base.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class ProductsPage(BasePage):
    PRODUCT_LIST = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    FIRST_VIEW_PRODUCT = (By.XPATH, "(//a[text()='View Product'])[1]")
    MODAL_OK_BUTTON = (By.XPATH, '//*[@id="cartModal"]/div/div/div[3]/button')
    ALL_PRODUCTS_HEADER = (By.XPATH, "//h2[contains(text(),'All Products')]")
    PRODUCT_LIST = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    SEARCH_INPUT = (By.XPATH, '//*[@id="search_product"]')
    SEARCH_BUTTON = (By.XPATH, '//*[@id="submit_search"]')
    SEARCHED_PRODUCTS_HEADER = (By.XPATH, "//h2[contains(text(),'Searched Products')]")
    SEARCHED_PRODUCT_LIST = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    FIRST_PRODUCT = (By.CSS_SELECTOR, ".features_items .product-image-wrapper:nth-child(1)")
    SECOND_PRODUCT = (By.CSS_SELECTOR, ".features_items .product-image-wrapper:nth-child(2)")
    ADD_TO_CART_BUTTON = (By.XPATH, ".//a[contains(text(),'Add to cart')]")
    FIRST_PRODUCT = (By.XPATH, "(//div[@class='productinfo text-center'])[1]")
    SECOND_PRODUCT = (By.XPATH, "(//div[@class='productinfo text-center'])[2]")
    FIRST_PRODUCT_ADD = (By.XPATH, "(//a[contains(text(),'Add to cart')])[1]")
    SECOND_PRODUCT_ADD = (By.XPATH, '/html/body/section[2]/div[1]/div/div[2]/div/div[3]/div/div[1]/div[2]')
    CONTINUE_SHOPPING_BTN = (By.XPATH, "//button[text()='Continue Shopping']")
    VIEW_CART_BTN = (By.XPATH, "//a[@href='/view_cart']")
    VIEW_PRODUCT = (By.XPATH, '/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[2]/ul/li/a')  # Adjust if needed
    WRITE_REVIEW_TEXT = (By.XPATH, '/html/body/section/div/div/div[2]/div[3]/div[1]/ul/li/a')

    NAME_INPUT = (By.ID, "name")
    EMAIL_INPUT = (By.ID, "email")
    REVIEW_TEXTAREA = (By.ID, "review")
    SUBMIT_REVIEW_BTN = (By.ID, "button-review")
    SUCCESS_MSG = (By.XPATH, "//span[contains(text(),'Thank you for your review.')]")


    
    
    
    def add_first_product_to_cart(self):
        self.click_operation(self.FIRST_PRODUCT_ADD)

    def add_second_product_to_cart(self):
        self.click_operation(self.SECOND_PRODUCT_ADD)

    def click_continue_shopping(self):
        self.click_operation(self.CONTINUE_SHOPPING_BTN)

    def click_view_cart(self):
        self.click_operation(self.VIEW_CART_BTN)
    
    
    def is_all_products_visible(self):
        return self.is_visible((By.XPATH, "//h2[text()='All Products']"))

    def is_product_list_visible(self):
        try:
            products = self.finf_multiple_web_elements(self.PRODUCT_LIST)
            return len(products) > 0
        except:
            return False
    
    def search_product(self, product_name):
        self.enter_text(self.SEARCH_INPUT, product_name)
        self.click_operation(self.SEARCH_BUTTON) 
        
    def is_searched_products_visible(self):
        return self.is_visible(self.SEARCHED_PRODUCTS_HEADER)       

    def click_first_view_product(self):
        self.click_operation(self.FIRST_VIEW_PRODUCT)
        try:
            WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable(self.MODAL_OK_BUTTON))
            self.click_operation(self.MODAL_OK_BUTTON)
            print("Modal OK button clicked")
        except:
            print("No modal appeared")
            
    
    def hover_and_add_to_cart(self, product_locator):
        # Re-find the product element every time
        self.driver.execute_script("window.scrollBy(0,500)")
        product = self.find_web_element(product_locator)
        
        # Scroll product into view
        #self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", product)
        
        # Hover over the product
        self.actions.move_to_element(product).perform()
        
        # Click 'Add to cart' button relative to the product
        add_button = product.find_element(*self.ADD_TO_CART_BUTTON)
        self.actions.click(add_button).perform()
                
        


    def add_all_search_results_to_cart(self):
        """Add all products from the current search results to cart"""
        products = self.finf_multiple_web_elements(self.SEARCHED_PRODUCT_LIST)
        for product in products:
            try:
                # Hover over product (optional)
                self.actions.move_to_element(product).perform()
                # Click the 'Add to cart' button
                add_btn = product.find_element(*self.ADD_TO_CART_BUTTON)
                self.actions.click(add_btn).perform()
                print("Added a searched product to cart")
            except:
                print("Could not add a product to cart")

    def are_search_results_displayed(self):
        """Check if searched products list is displayed"""
        try:
            products = self.finf_multiple_web_elements(self.SEARCHED_PRODUCT_LIST)
            return len(products) > 0
        except:
            return False
    
    def click_first_view_product(self):
        self.click_operation(self.VIEW_PRODUCT)

    

    def submit_review(self, name, email, review):
        self.enter_text(self.NAME_INPUT, name)
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.REVIEW_TEXTAREA, review)
        self.click_operation(self.SUBMIT_REVIEW_BTN)

    def is_review_success_message_visible(self):
        return self.is_element_visible(self.SUCCESS_MSG)
    def is_write_review_visible(self):
        self.scroll_to_element(self.WRITE_REVIEW_TEXT)
        return self.is_element_visible(self.WRITE_REVIEW_TEXT)
    
        