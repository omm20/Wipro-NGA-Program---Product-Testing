from base.base_page import BasePage
from selenium.webdriver.common.by import By

class CheckoutPage(BasePage):
    ADDRESS_DETAILS_SECTION = (By.XPATH, "//h2[contains(text(),'Address Details')]")
    REVIEW_ORDER_SECTION = (By.XPATH, "//h2[contains(text(),'Review Your Order')]")
    COMMENT_TEXTAREA = (By.NAME, "message")
    PLACE_ORDER_BUTTON = (By.XPATH,'//*[@id="cart_items"]/div/div[7]/a')

    def is_address_visible(self):
        return self.is_visible(self.ADDRESS_DETAILS_SECTION)

    def is_review_order_visible(self):
        return self.is_visible(self.REVIEW_ORDER_SECTION)

    def enter_comment(self, comment_text):
        self.enter_text(self.COMMENT_TEXTAREA, comment_text)

    def click_place_order(self):
        self.click_operation(self.PLACE_ORDER_BUTTON)
        
    #testcase---23    
    DELIVERY_ADDRESS = (By.XPATH, '//*[@id="address_delivery"]')
    BILLING_ADDRESS = (By.XPATH, '//*[@id="address_invoice"]')
    DELETE_ACCOUNT = (By.XPATH, "//a[text()='Delete Account']")
    ACCOUNT_DELETED = (By.XPATH, "//b[text()='Account Deleted!']")
    CONTINUE_BTN = (By.XPATH, "//a[@data-qa='continue-button']")

    def get_delivery_address(self):
        return self.get_text(self.DELIVERY_ADDRESS)

    def get_billing_address(self):
        return self.get_text(self.BILLING_ADDRESS)

    def click_delete_account(self):
        self.click_operation(self.DELETE_ACCOUNT)

    def is_account_deleted(self):
        return self.is_element_visible(self.ACCOUNT_DELETED)

    def click_continue_after_delete(self):
        self.click_operation(self.CONTINUE_BTN) 
        
    def verify_address_and_review(self):
        return self.driver.find_element(By.XPATH, "//h2[text()='Address Details']").is_displayed() and \
               self.driver.find_element(By.XPATH, "//h2[text()='Review Your Order']").is_displayed()        
