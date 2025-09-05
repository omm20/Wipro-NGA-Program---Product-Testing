import pytest
from pages.home_page import HomePage
from pages.login_page import LoginPage
from config.config import Config
from time import sleep

@pytest.mark.usefixtures("setup")
class TestLoginInvalid:
    def test_login_with_invalid_credentials(self,):
        
        log_in = LoginPage(self.driver)

        # Step 1 & 2: Launch browser and navigate
        home= HomePage(self.driver)

        # 3.
        home.home_page()
        sleep(1)
        title = self.driver.title
        assert title == 'Automation Exercise'
        print('Verify that home page is visible successfully')
        # Step 4: Click on 'Signup / Login'
        log_in.click_signup_login()

        # Step 5: Verify 'Login to your account' is visible
        

        # Step 6: Enter incorrect email and password
        log_in.login("wrongemail@test.com","wrongpassword" )

        # Step 7: Click 'login' button
        log_in.click_login()

        # Step 8: Verify error message is visible
        assert log_in.error_message()
