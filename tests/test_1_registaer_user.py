import pytest
from time import sleep
from pages.home_page import HomePage
from pages.register_page import SignupLoginPage
from pages.account_info_page import AccountInfoPage
from pages.delete_page import DeletePage


@pytest.mark.usefixtures('setup')
class Test:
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
        signup_signin_obj.signup('pravika', 'pravika@gmail.com')
        # 8
        enter_ac_info_text = signup_signin_obj.visible_enter_ac_info()
        assert enter_ac_info_text == 'ENTER ACCOUNT INFORMATION'
        print("Verify that 'ENTER ACCOUNT INFORMATION' is visible")

        # 9
        ac_info_obj = AccountInfoPage(self.driver)
        ac_info_obj.account_detals('mrs', 'pravika@2002', '02', 'Nov', '2024')

        # 10 & 11
        ac_info_obj.check_box('newsletter')
        # 12 & 13
        ac_info_obj.address_info('Pravika','Sharma','Wipro','Majitha', 'Asr','India','punjab','pb','206251',6395947612)
        # 14
        ac_created_text = ac_info_obj.visible_account_created()

        assert ac_created_text == 'ACCOUNT CREATED!'
        print("Verify that 'ACCOUNT CREATED!' is visible")

        # 15
        ac_info_obj.click_continue()

        # 16
        logged_as_text = ac_info_obj.logged_as()
        print(logged_as_text)

        # 17
        del_obj = DeletePage(self.driver)
        del_obj.delete_account()

        # 18
        del_ac_text = del_obj.visible_ac_deleted()
        assert del_ac_text == 'ACCOUNT DELETED!'
        print("Verify that 'ACCOUNT DELETED!' is visible")
        del_obj.click_continue()

        sleep(3)