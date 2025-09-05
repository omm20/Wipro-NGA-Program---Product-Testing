import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from time import sleep
@pytest.mark.usefixtures('setup')

class TestCase4:
    def test_logout_user(self):
        home_page_obj = HomePage(self.driver)

        # 3.
        home_page_obj.home_page()
        sleep(1)
        title = self.driver.title
        assert title == 'Automation Exercise'
        print('Verify that home page is visible successfully')

        login_page=LoginPage(self.driver)
        login_page.click_signup_login()
        sleep(2)
        
        login_user_text=login_page.vesible_login_user_text()
        assert "Login to your account" in login_user_text
        print("Verify 'Login to your account' is visible")
        
        login_page.login("userO@gmail.com","userO@123")
        login_as=login_page.verify_login_as()
        assert "Logged in as userO" in login_as
        print("Verify that 'Logged in as username' is visible")       
        
        sleep(2)
        login_page.click_logout()
        