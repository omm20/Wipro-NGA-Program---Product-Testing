from selenium.webdriver.common.by import By
from base.base_page import BasePage

class AccountCreatedPage(BasePage):
    ACCOUNT_CREATED_MSG = (By.XPATH, "//b[text()='Account Created!']")
    CONTINUE_BTN = (By.XPATH, "//a[@data-qa='continue-button']")

    def is_account_created(self):
        return self.is_visible(self.ACCOUNT_CREATED_MSG)

    def click_continue(self):
        self.click_operation(self.CONTINUE_BTN)
