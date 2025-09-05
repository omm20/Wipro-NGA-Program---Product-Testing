from selenium.webdriver.common.by import By
from base.base_page import BasePage

class CasePage(BasePage):
    TESTCASE_BTN=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a')
    TEST_TITLE=(By.XPATH,'//*[@id="form"]/div/div[1]/div/h2')
    
    
    def click_case_page(self):
        self.find_web_element(self.TESTCASE_BTN).click()
        
    def verify_test_title(self):
        self.find_web_element(self.TEST_TITLE).is_displayed()
             
        
    