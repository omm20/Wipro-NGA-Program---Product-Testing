# tests/test_place_order_register_before_checkout.py
import pytest
from pages.home_page import HomePage
from pages.signup_page import SignupPage
from pages.account_page import AccountPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage

from pages.account_info_page import AccountInfoPage
from pages.account_deleted_page import AccountDeletedPage
from pages.register_page import SignupLoginPage
from time import sleep
import uuid


@pytest.mark.usefixtures("setup")
class TestPlaceOrderRegisterBeforeCheckout:

    def test_place_order_register_before_checkout(self):
        home = HomePage(self.driver)
        signup = SignupPage(self.driver)
        account = AccountPage(self.driver)
        products = ProductsPage(self.driver)
        cart = CartPage(self.driver)
        checkout = CheckoutPage(self.driver)
        payment = PaymentPage(self.driver)
        deleted_Page =AccountDeletedPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 4: Click Signup/Login
        home.click_signup_login()
        print(" Clicked Signup/Login")

        # Step 5: Fill all details in Signup and create account
        
        signup_signin_obj = SignupLoginPage(self.driver)
        signup_signin_obj.signup_loginin_button()
        new_user_signup_text = signup_signin_obj.visible_new_user()
        # 5
        assert 'New User Signup!' in new_user_signup_text
        print("Verify 'New User Signup!' is visible")
        # 6 & 7
        signup_signin_obj.signup('pravika', 'pravika111@gmail.com')
        # 8
        enter_ac_info_text = signup_signin_obj.visible_enter_ac_info()
        assert enter_ac_info_text == 'ENTER ACCOUNT INFORMATION'
        print("Verify that 'ENTER ACCOUNT INFORMATION' is visible")

        # 9
        ac_info_obj = AccountInfoPage(self.driver)
        ac_info_obj.account_detals('mr', 'pravika@123', '11', 'September', '2004')

        # 10 & 11
        ac_info_obj.check_box('newsletter')
        # 12 & 13
        ac_info_obj.address_info('Pravika','Sharma','Wipro','Majita', 'Asr','India','pun','asr','206251',6395947612)
        # 14
        ac_created_text = ac_info_obj.visible_account_created()

        assert ac_created_text == 'ACCOUNT CREATED!'
        print("Verify that 'ACCOUNT CREATED!' is visible")

        # Step 6: Verify 'ACCOUNT CREATED!' and click Continue
        assert account.is_account_created()
        account.click_continue_button()
        print(" Account created successfully")

        # Step 7: Verify 'Logged in as username'
        element_text= self.driver.find_element("xpath",'//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a').text
        assert "Logged in as pravika" in element_text
        print(" Logged in as user verified")

        # Step 8: Add products to cart
        home.click_products()
        products.add_first_product_to_cart()
        products.click_continue_shopping()
        products.add_second_product_to_cart()
        products.click_view_cart()

        print(" Products added to cart")

        # Step 9-10: Verify cart page
        assert cart.is_cart_visible()
        print(" Cart page is visible")

        # Step 11: Click Proceed To Checkout
        cart.click_proceed_to_checkout()
        print(" Proceeded to checkout")

        # Step 12: Verify Address and Review Order
        assert checkout.is_address_visible()
        assert checkout.is_review_order_visible()
        print(" Address & Review Order verified")

        # Step 13: Enter comment & Place Order
        checkout.enter_comment("Please deliver between 9AM-12PM")
        checkout.click_place_order()
        print(" Comment entered & clicked Place Order")
        # Step 14: Enter payment details & confirm
        payment.enter_payment_details_and_pay("Pravika Sharma", "4111111111111111", "123", "12", "2026")
        assert payment.is_order_successful()
        print(" Payment successful & order confirmed")

       
        # Step 15: Verify success message
        assert payment.is_order_successful()
        print(" Order confirmed successfully")

        # Step 16: Delete Account
        deleted_Page.delete_account()
        assert deleted_Page.is_account_deleted()
        account.click_continue_button()
        print(" Account deleted successfully")
