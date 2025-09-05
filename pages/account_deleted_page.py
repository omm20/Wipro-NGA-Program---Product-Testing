from selenium.webdriver.common.by import By
from base.base_page import BasePage

class AccountDeletedPage(BasePage):
    DELETE_ACCOUNT_BTN = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a')
    ACCOUNT_DELETED_MSG = (By.XPATH, "//b[text()='Account Deleted!']")
    CONTINUE_BTN = (By.XPATH, "//a[@data-qa='continue-button']")

    def delete_account(self):
        self.click_operation(self.DELETE_ACCOUNT_BTN)

    def is_account_deleted(self):
        return self.is_visible(self.ACCOUNT_DELETED_MSG)

    def click_continue(self):
        self.click_operation(self.CONTINUE_BTN)
