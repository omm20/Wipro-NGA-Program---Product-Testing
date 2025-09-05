
from selenium.webdriver.common.by import By

class AccountPage:
    def __init__(self, driver):
        self.driver = driver
        # Locators (signup form)
        self.password_input = (By.ID, "password")
        self.first_name_input = (By.ID, "first_name")
        self.last_name_input = (By.ID, "last_name")
        self.address_input = (By.ID, "address1")
        self.country_dropdown = (By.ID, "country")
        self.state_input = (By.ID, "state")
        self.city_input = (By.ID, "city")
        self.zipcode_input = (By.ID, "zipcode")
        self.mobile_input = (By.ID, "mobile_number")
        self.create_account_btn = (By.XPATH, "//button[@data-qa='create-account']")

        # Verification
        self.account_created_msg = (By.XPATH, "//h2[@data-qa='account-created']")
        self.continue_button = (By.XPATH, "//a[@data-qa='continue-button']")

    def click_continue_button(self):
        self.driver.find_element(*self.continue_button).click()

    def fill_account_details(self, password, fname, lname, address, country, state, city, zipcode, mobile):
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.first_name_input).send_keys(fname)
        self.driver.find_element(*self.last_name_input).send_keys(lname)
        self.driver.find_element(*self.address_input).send_keys(address)

        # Country dropdown handle
        from selenium.webdriver.support.ui import Select
        Select(self.driver.find_element(*self.country_dropdown)).select_by_visible_text(country)

        self.driver.find_element(*self.state_input).send_keys(state)
        self.driver.find_element(*self.city_input).send_keys(city)
        self.driver.find_element(*self.zipcode_input).send_keys(zipcode)
        self.driver.find_element(*self.mobile_input).send_keys(mobile)

    def click_create_account(self):
        self.driver.find_element(*self.create_account_btn).click()

    def is_account_created(self):
        return self.driver.find_element(*self.account_created_msg).is_displayed()
