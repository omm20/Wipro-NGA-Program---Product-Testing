from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select

class BasePage:
    
    def __init__(self, driver, timeout = 10):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, timeout)
        self.actions = ActionChains(self.driver)
    
    def find_web_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def finf_multiple_web_elements(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))
    
    def enter_text(self, locator, text):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.actions.click(element).send_keys(text).perform()
    
    def click_operation(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.actions.click(element).perform()
    
    def context_click_opeartion(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.actions.context_click(element).perform()
    
    def double_click_operation(self, locator):
        button = self.wait.until(EC.element_to_be_clickable(locator))
        self.actions.double_click(button).perform()
    
    def presence_of_element(self, locator):
        button = self.wait.until(EC.presence_of_element_located(locator))
        self.actions.click(button).perform()

    def scroll_by(self, x=0, y=100):
        self.driver.execute_script(f"window.scrollBy({x}, {y})")
    
    def scrollTo_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")  
        
    def is_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False    
        
    def wait_for_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text    
    
    def is_element_visible(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except:
            return False
        
    def scroll_to_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    def select_dropdown(self, locator, value):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        select = Select(element)
        select.select_by_visible_text(value)
    
    def wait_for_visibility(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()
    