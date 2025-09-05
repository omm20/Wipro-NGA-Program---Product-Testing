import pytest
from time import sleep
from pages.home_page import HomePage
from pages.register_page import SignupLoginPage



@pytest.mark.usefixtures('setup')
class TestCase5:
    def test(self):
        
        home_page_obj = HomePage(self.driver)
        

        # 3.
        home_page_obj.home_page()
        sleep(1)
        title = self.driver.title
        assert title == 'Automation Exercise'
        print('Verify that home page is visible successfully')

        # 4
        signup_signin_obj = SignupLoginPage(self.driver)
        signup_signin_obj.signup_loginin_button()
        new_user_signup_text = signup_signin_obj.visible_new_user()
        # 5
        assert 'New User Signup!' in new_user_signup_text
        print("Verify 'New User Signup!' is visible")
        # 6 & 7
        signup_signin_obj.signup('Omm', 'varun1123@gmail.com')
        
        
        
        signup_signin_obj.email_already_exist()
        print("Verify error 'Email Address already exist!' is visible")