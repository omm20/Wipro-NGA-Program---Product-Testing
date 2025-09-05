from base.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage(BasePage):
    HOME_PAGE_LOCATOR = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[1]/a')
    PRODUCTS_BUTTON = (By.XPATH, "//a[@href='/products']")
    HOME_LOGO = (By.XPATH, "//div[@class='logo pull-left']")
    SUBSCRIPTION_TEXT = (By.XPATH, "//h2[contains(text(),'Subscription')]")
    SUBSCRIPTION_INPUT = (By.ID, "susbscribe_email")  
    SUBSCRIPTION_BUTTON = (By.ID, "subscribe")  
    SUBSCRIPTION_SUCCESS = (By.XPATH, '//*[@id="footer"]/div[1]/div/div/div[1]')
    FIRST_PRODUCT_VIEW = (By.XPATH, "(//a[text()='View Product'])[1]")
    HOME_VISIBLE = (By.XPATH, "//div[@class='logo pull-left']")
    FIRST_PRODUCT_ADD = (By.XPATH, "(//a[contains(text(),'Add to cart')])[1]")
    CONTINUE_SHOPPING_BTN = (By.XPATH, "//button[text()='Continue Shopping']")
    CART_BTN = (By.XPATH, "//a[@href='/view_cart']")
    SIGNUP_LOGIN_BTN = (By.XPATH, "//a[@href='/login']") 
    lOGGED_IN_AS = (By.XPATH, "//a[contains(text(), 'Logged in as')]")
    CATEGORIES_PANEL = (By.XPATH, "//div[@class='left-sidebar']")
    WOMEN_CATEGORY = (By.XPATH, "//a[@href='#Women']")
    WOMEN_DRESS = (By.XPATH, "//a[contains(text(),'Dress')]")
    MEN_CATEGORY = (By.XPATH, '//*[@id="accordian"]/div[2]/div[1]/h4/a')
    MEN_TSHIRTS = (By.XPATH, '//*[@id="Men"]/div/ul/li[1]')
    RECOMMENDED_SECTION = (By.XPATH, "//h2[text()='recommended items']")
    RECOMMENDED_PRODUCT = (By.XPATH, '//*[@id="recommended-item-carousel"]/div/div[1]/div[1]/div/div/div/a')
    
    def home_page(self):
        self.click_operation(self.HOME_PAGE_LOCATOR)
        
    def click_first_view_product(self):
        self.click_operation(self.FIRST_PRODUCT_VIEW)    
        
    def is_home_visible(self):
        return self.is_visible(self.HOME_LOGO)
    
    
        
    def click_products(self):
        self.click_operation(self.PRODUCTS_BUTTON) 
        
    def scroll_to_subscription(self):
        self.scroll_by(0, 1000)  # Scroll down to footer; adjust y if needed

    def is_subscription_visible(self):
        return self.is_visible(self.SUBSCRIPTION_TEXT)
    

    def enter_subscription_email(self, email):
        self.enter_text(self.SUBSCRIPTION_INPUT, email)
        self.click_operation(self.SUBSCRIPTION_BUTTON)

    def is_subscription_success_visible(self):
        return self.is_visible(self.SUBSCRIPTION_SUCCESS)    
    
    def is_home_visible(self):
        return self.is_visible(self.HOME_VISIBLE)

    def add_first_product_to_cart(self):
        self.click_operation(self.FIRST_PRODUCT_ADD)

    def click_continue_shopping(self):
        self.click_operation(self.CONTINUE_SHOPPING_BTN)

    def click_cart(self):
        self.click_operation(self.CART_BTN)
        
    def click_signup_login(self):
        self.click_operation(self.SIGNUP_LOGIN_BTN)    
        
    def is_logged_in_as(self, username):
        element=self.is_visible(self.lOGGED_IN_AS).text  
        return username in element
     
    def is_logged_in_as_safe(self, username, timeout=10):
        """
        Check if the logged-in text contains the username.
        Uses explicit wait to ensure element is visible.
        """
        element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(self.lOGGED_IN_AS)
        )
        return username in element.text    
    
    
    def are_categories_visible(self):
        return self.is_visible(self.CATEGORIES_PANEL)

    def click_women_category(self):
        self.click_operation(self.WOMEN_CATEGORY)

    def click_women_dress(self):
        self.click_operation(self.WOMEN_DRESS)

    def click_men_category(self):
        self.click_operation(self.MEN_CATEGORY)

    def click_men_tshirts(self):
        self.driver.find_element("xpath",'//*[@id="Men"]/div/ul/li[1]/a').click()
        
    def scroll_to_recommended(self):
        self.scroll_to_element(self.RECOMMENDED_SECTION)

    def is_recommended_visible(self):
        return self.is_element_visible(self.RECOMMENDED_SECTION)

    def add_recommended_product_to_cart(self):
        self.find_web_element(self.RECOMMENDED_PRODUCT).click()
        
        print("Clicked on Add To Cart from Recommended section")

    def click_view_cart(self):
        self.find_web_element(self.CART_BTN).click()
        print("Clicked View Cart button")    
        
    
    
    #TESTCASE--->25
    SUBSCRIPTION_SECTION = (By.XPATH, "//h2[text()='Subscription']")
    SCROLL_UP_ARROW = (By.ID, "scrollUp")  
    FULL_FLEDGED_TEXT = (By.XPATH, "//h2[contains(text(),'Full-Fledged practice website for Automation Engineers')]")

    
    
    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    def click_scroll_up_arrow(self):
        self.click_operation(self.SCROLL_UP_ARROW)

    def is_full_fledged_text_visible(self):
        return self.wait_for_visibility(self.FULL_FLEDGED_TEXT)    
    
    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
