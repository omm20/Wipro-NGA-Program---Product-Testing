from selenium.webdriver.common.by import By
from base.base_page import BasePage

class PaymentPage(BasePage):
    NAME_ON_CARD = (By.XPATH, '//*[@id="payment-form"]/div[1]/div/input')
    CARD_NUMBER = (By.XPATH,'//*[@id="payment-form"]/div[2]/div/input' )
    CVC = (By.XPATH, '//*[@id="payment-form"]/div[3]/div[1]/input')
    EXPIRY_MONTH = (By.XPATH, '//*[@id="payment-form"]/div[3]/div[2]/input')
    EXPIRY_YEAR = (By.XPATH, '//*[@id="payment-form"]/div[3]/div[3]/input')
    PAY_BTN = (By.XPATH, '//*[@id="submit"]')

    SUCCESS_MSG = (By.XPATH, "//*[contains(text(),'Congratulations! Your order has been confirmed!')]")

    def enter_payment_details_and_pay(self, name, card, cvc, month, year):
        self.enter_text(self.NAME_ON_CARD, name)
        self.enter_text(self.CARD_NUMBER, card)
        self.enter_text(self.CVC, cvc)
        self.enter_text(self.EXPIRY_MONTH, month)
        self.enter_text(self.EXPIRY_YEAR, year)
        self.click_operation(self.PAY_BTN)

    def is_order_successful(self):
        return self.is_visible(self.SUCCESS_MSG)
    
    
    def click_download_invoice(self):
        self.driver.find_element(By.XPATH, "//a[text()='Download Invoice']").click()

    def click_continue(self):
        self.driver.find_element(By.XPATH, "//a[text()='Continue']").click()