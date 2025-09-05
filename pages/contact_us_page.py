from selenium.webdriver.common.by import By
from base.base_page import BasePage
import os

class ContactUsPage(BasePage):
    CONTACT_US_BTN = (By.XPATH, "//a[contains(text(),'Contact us')]")
    GET_IN_TOUCH_TEXT = (By.XPATH, "//h2[text()='Get In Touch']")
    NAME_INPUT = (By.XPATH, "//input[@name='name']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    SUBJECT_INPUT = (By.XPATH, "//input[@name='subject']")
    MESSAGE_INPUT = (By.XPATH, "//textarea[@name='message']")
    UPLOAD_FILE_INPUT = (By.XPATH, "//input[@name='upload_file']")
    SUBMIT_BTN = (By.XPATH, "//input[@name='submit']")
    SUCCESS_MSG = (By.XPATH, "//div[text()='Success! Your details have been submitted successfully.']")
    HOME_BTN = (By.XPATH, "//a[contains(text(),'Home')]")

    def click_contact_us(self):
        self.find_web_element(self.CONTACT_US_BTN).click()

    def is_get_in_touch_visible(self):
        return self.find_web_element(self.GET_IN_TOUCH_TEXT).is_displayed

    def fill_contact_form(self, name, email, subject, message, file_path):
        self.enter_text(self.NAME_INPUT, name)
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.SUBJECT_INPUT, subject)
        self.enter_text(self.MESSAGE_INPUT, message)
        #elf.driver.find_element(*self.UPLOAD_FILE_INPUT).send_keys(file_path)

    def click_submit(self):
        self.find_web_element(self.SUBMIT_BTN).click()

    def accept_alert(self):
        alert = self.driver.switch_to.alert
        alert.accept()

    def is_success_message_visible(self):
        return self.find_web_element(self.SUCCESS_MSG).is_displayed

    def click_home(self):
        self.find_web_element(self.HOME_BTN).click()
    
    def click_contact_us(self):
     self.find_web_element(self.CONTACT_US_BTN).click()