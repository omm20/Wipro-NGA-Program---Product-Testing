from selenium.webdriver.common.by import By
from base.base_page import BasePage

class LoginPage(BasePage):


    # Locators
    SIGNUP_LOGIN_BTN = (By.XPATH, "//a[normalize-space()='Signup / Login']")
    LOGIN_TITLE = (By.XPATH, "//h2[normalize-space()='Login to your account']")
    EMAIL_INPUT = (By.XPATH, "//input[@data-qa='login-email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@data-qa='login-password']")
    LOGIN_BTN = (By.XPATH, "//button[normalize-space()='Login']")
    LOGGED_IN_TEXT = (By.XPATH, "//li/a[contains(text(),'Logged in as')]")
    CHECK_LOGIN_TEXT=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/h2')
    LOGIN_AS=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a')
    ERROR_MSG=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/form/p')
    LOGOUT_BTN=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[4]/a')


    # Actions
    def click_signup_login(self):
        self.driver.find_element(*self.SIGNUP_LOGIN_BTN).click()

    def verify_login_title(self):
        return self.driver.find_element(*self.LOGIN_TITLE).is_displayed()

    def login(self, email, password):
        # self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        # self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        # self.driver.find_element(*self.LOGIN_BTN).click()
        self.enter_text(self.EMAIL_INPUT,email)
        self.enter_text(self.PASSWORD_INPUT,password)
        self.click_operation(self.LOGIN_BTN)
        
    def error_message(self):
        return self.driver.find_element(*self.ERROR_MSG).text 
    

    def verify_logged_in(self):
        return self.driver.find_element(*self.LOGGED_IN_TEXT).is_displayed()
    def vesible_login_user_text(self):
        return self.find_web_element(self.CHECK_LOGIN_TEXT).text
    def verify_login_as(self):
        return self.find_web_element(self.LOGIN_AS).text
    
    def click_login(self):
        self.find_web_element(self.LOGIN_BTN).click()
    
    def click_logout(self):
        self.find_web_element(self.LOGOUT_BTN).click()    

