from selenium.webdriver.common.by import By
from base.base_page import BasePage

class SignupLoginPage(BasePage):
    NAME_INPUT = (By.NAME, "name")
    EMAIL_INPUT = (By.XPATH, "//input[@data-qa='signup-email']")
    SIGNUP_BTN = (By.XPATH, "//button[@data-qa='signup-button']")

    # After signup → Account Info form locators
    PASSWORD_INPUT = (By.ID, "password")
    DAY_DROPDOWN = (By.ID, "days")
    MONTH_DROPDOWN = (By.ID, "months")
    YEAR_DROPDOWN = (By.ID, "years")
    NEWSLETTER_CHECKBOX = (By.ID, "newsletter")
    FIRSTNAME_INPUT = (By.ID, "first_name")
    LASTNAME_INPUT = (By.ID, "last_name")
    ADDRESS_INPUT = (By.ID, "address1")
    COUNTRY_DROPDOWN = (By.ID, "country")
    STATE_INPUT = (By.ID, "state")
    CITY_INPUT = (By.ID, "city")
    ZIPCODE_INPUT = (By.ID, "zipcode")
    MOBILE_INPUT = (By.ID, "mobile_number")
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[@data-qa='create-account']")

    def signup_new_user(self, name, email, password):
        self.enter_text(self.NAME_INPUT, name)
        self.enter_text(self.EMAIL_INPUT, email)
        self.click_operation(self.SIGNUP_BTN)

        self.enter_text(self.PASSWORD_INPUT, password)
        self.enter_text(self.FIRSTNAME_INPUT, "Test")
        self.enter_text(self.LASTNAME_INPUT, "User")
        self.enter_text(self.ADDRESS_INPUT, "123 Street")
        self.enter_text(self.STATE_INPUT, "UP")
        self.enter_text(self.CITY_INPUT, "Lucknow")
        self.enter_text(self.ZIPCODE_INPUT, "226001")
        self.enter_text(self.MOBILE_INPUT, "9876543210")
        self.click_operation(self.CREATE_ACCOUNT_BTN)
