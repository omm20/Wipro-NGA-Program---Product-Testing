import pytest
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from pages.signup_page import SignupPage
from pages.account_page import AccountPage
from pages.signup_login_page import SignupLoginPage
from pages.account_info_page import AccountInfoPage
from pages.register_page import SignupLoginPage
from pages.delete_page import DeletePage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestDownloadInvoice:

    def test_download_invoice_after_purchase(self):
        home = HomePage(self.driver)
        cart = CartPage(self.driver)
        checkout = CheckoutPage(self.driver)
        payment = PaymentPage(self.driver)
        signup = SignupPage(self.driver)
        account = AccountPage(self.driver)
        signup_login=SignupLoginPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 4: Add products to cart
        home.add_first_product_to_cart()
        home.click_continue_shopping()
        home.add_recommended_product_to_cart()
        home.click_view_cart()
        
        # Step 5:5. Click 'Cart' button
        home.click_cart()
 

        # Step 6: Verify cart page displayed
        assert cart.is_cart_visible()
        print("Cart page displayed")
        sleep(2)

        # Step 7: Click Proceed To Checkout
        cart.click_proceed_to_checkout()

        # Step 8: Click Register / Login
        cart.click_register_login()
        
        

        #home.click_signup_login()

        # Step 9:  Fill all details in Signup and create account

        
        signup_signin_obj = SignupLoginPage(self.driver)
        signup_signin_obj.signup_loginin_button()
        new_user_signup_text = signup_signin_obj.visible_new_user()
        
        assert 'New User Signup!' in new_user_signup_text
        print("Verify 'New User Signup!' is visible")
        sleep(2)
        
        signup_signin_obj.signup('tarun1', 'tarun9125@gmail.com')
        
        enter_ac_info_text = signup_signin_obj.visible_enter_ac_info()
        assert enter_ac_info_text == 'ENTER ACCOUNT INFORMATION'
        print("Verify that 'ENTER ACCOUNT INFORMATION' is visible")
        sleep(2)

        
        ac_info_obj = AccountInfoPage(self.driver)
        ac_info_obj.account_detals('mr', 'tarun@123', '11', 'September', '2004')

        
        ac_info_obj.check_box('newsletter')
        
        ac_info_obj.address_info('tarun','Sharma','Wipro','batala', 'Asr','India','Pun','Asr','206251',6395947612)
        # Step 10 :Verify 'ACCOUNT CREATED!' and click 'Continue' button
        ac_created_text = ac_info_obj.visible_account_created()

        assert ac_created_text == 'ACCOUNT CREATED!'
        print("Verify that 'ACCOUNT CREATED!' is visible")
        sleep(2)
        
        ac_info_obj.click_continue()

        # Step 11: Verify Logged in as username
        logged_as_text = ac_info_obj.logged_as()
        print(logged_as_text)

        # Step 12: Click Cart again
        home.click_cart()

        # Step 13: Proceed to checkout
        cart.click_proceed_to_checkout()

        # Step 14: Verify Address & Review Order
        assert checkout.verify_address_and_review()
        sleep(2)

        # Step 15: Enter comment and place order
        checkout.enter_comment("Please deliver quickly")
        checkout.click_place_order()

        # Step 16–17: Enter payment and confirm
        payment.enter_payment_details_and_pay("Test User", "4111111111111111", "123", "12", "2025")
        

        # Step 18: Verify success message
        assert payment.is_order_successful()
        print("Order confirmed successfully")
        sleep(2)

        # Step 19: Download Invoice
        payment.click_download_invoice()
        print("Invoice download triggered (verify in downloads folder)")

        # Step 20: Click Continue
        payment.click_continue()

        # Step 21: Delete Account
        del_obj = DeletePage(self.driver)
        del_obj.delete_account()

        # Step 22:Verify 'ACCOUNT DELETED!' and click 'Continue' button

        del_ac_text = del_obj.visible_ac_deleted()
        assert del_ac_text == 'ACCOUNT DELETED!'
        print("Verify that 'ACCOUNT DELETED!' is visible")
        del_obj.click_continue()

        sleep(3)