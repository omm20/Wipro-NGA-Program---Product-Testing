from selenium.webdriver.common.by import By
from pages.account_page import AccountPage
from base.base_page import BasePage

class SignupPage(BasePage):
    def __init__(self, driver):
        self.driver = driver
        self.name_input = (By.NAME, "name")
        self.email_input = (By.XPATH, "//input[@data-qa='signup-email']")
        self.signup_btn = (By.XPATH, "//button[@data-qa='signup-button']")

    def enter_name_email(self, name, email):
        self.driver.find_element(*self.name_input).send_keys(name)
        self.driver.find_element(*self.email_input).send_keys(email)

    def click_signup(self):
        self.driver.find_element(*self.signup_btn).click()

    
    def signup(self, name, email, password, title, fname, lname, country, city, address, state, zipcode, mobile):
        # Enter name + email
        self.enter_name_email(name, email)
        self.click_signup()

        # Use AccountPage for rest
        account = AccountPage(self.driver)
        account.fill_account_details(password, fname, lname, address, country, state, city, zipcode, mobile)
        account.click_create_account()
        return account.is_account_created()


    NAME_INPUT = (By.NAME, "name")
    EMAIL_INPUT = (By.XPATH, '//*[@id="form"]/div/div/div[3]/div/form/input[3]')
    PASSWORD_INPUT = (By.NAME, "password")
    ADDRESS_INPUT = (By.NAME, "address1")
    COUNTRY_DROPDOWN = (By.ID, "country")
    STATE_INPUT = (By.ID, "state")
    CITY_INPUT = (By.ID, "city")
    ZIPCODE_INPUT = (By.ID, "zipcode")
    MOBILE_INPUT = (By.ID, "mobile_number")
    SIGNUP_BUTTON = (By.XPATH, "//button[text()='Create Account']")

    def __init__(self, driver):
        super().__init__(driver)   

    def signup_user(self, name, email, password, address, country, state, city, zipcode, mobile):
        self.enter_text(self.NAME_INPUT, name)
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.enter_text(self.ADDRESS_INPUT, address)
        self.select_dropdown(self.COUNTRY_DROPDOWN, country)
        self.enter_text(self.STATE_INPUT, state)
        self.enter_text(self.CITY_INPUT, city)
        self.enter_text(self.ZIPCODE_INPUT, zipcode)
        self.enter_text(self.MOBILE_INPUT, mobile)
        self.click_operation(self.SIGNUP_BUTTON)