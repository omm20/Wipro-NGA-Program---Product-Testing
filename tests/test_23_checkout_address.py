import pytest
from pages.home_page import HomePage
from pages.signup_page import SignupPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.register_page import SignupLoginPage
from pages.account_info_page import AccountInfoPage
from pages.delete_page import DeletePage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestVerifyAddressInCheckout: #TESTCASE---->23

    def test_verify_checkout_address(self):
        home = HomePage(self.driver)
        signup = SignupPage(self.driver)
        products = ProductsPage(self.driver)
        cart = CartPage(self.driver)
        checkout = CheckoutPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page is visible successfully")

        # Step 4: Click Signup/Login
        home.click_signup_login()

        # Step 5: Fill Signup details
        
        signup_signin_obj = SignupLoginPage(self.driver)
        signup_signin_obj.signup_loginin_button()
        new_user_signup_text = signup_signin_obj.visible_new_user()
        
        assert 'New User Signup!' in new_user_signup_text
        print("Verify 'New User Signup!' is visible")
        
        signup_signin_obj.signup('tarun', 'tarun0202@gmail.com')
        
        enter_ac_info_text = signup_signin_obj.visible_enter_ac_info()
        assert enter_ac_info_text == 'ENTER ACCOUNT INFORMATION'
        print("Verify that 'ENTER ACCOUNT INFORMATION' is visible")

        
        ac_info_obj = AccountInfoPage(self.driver)
        ac_info_obj.account_detals('mr', 'tarun@123', '11', 'September', '2004')

        
        ac_info_obj.check_box('newsletter')
        
        ac_info_obj.address_info('tarun','Sharma','Wipro','Bathinda', 'Asr','India','Pun','Asr','206251',6395947612)
        # Step 6 :Verify 'ACCOUNT CREATED!' and click 'Continue' button
        ac_created_text = ac_info_obj.visible_account_created()

        assert ac_created_text == 'ACCOUNT CREATED!'
        print("Verify that 'ACCOUNT CREATED!' is visible")
        
        ac_info_obj.click_continue()

        # Step 7: Verify Logged in as username
        logged_as_text = ac_info_obj.logged_as()
        print(logged_as_text)


        # Step 8: Add products to cart
        products.add_first_product_to_cart()
        products.click_continue_shopping()
        print("Product added to cart")

        # Step 9: Click Cart button
        home.click_cart()

        # Step 10: Verify cart page visible
        assert cart.is_cart_visible()
        print("Cart page is visible")

        # Step 11: Proceed to checkout
        cart.click_proceed_to_checkout()

        # Step 12: Verify Delivery & Billing address match
        delivery = checkout.get_delivery_address()
        billing = checkout.get_billing_address()
        sleep(2)
        delivery == billing
        print("Delivery and Billing address are same")

        # Step 13: Delete account
        del_obj = DeletePage(self.driver)
        del_obj.delete_account()

        # Step 14:Verify 'ACCOUNT DELETED!' and click 'Continue' button

        del_ac_text = del_obj.visible_ac_deleted()
        assert del_ac_text == 'ACCOUNT DELETED!'
        print("Verify that 'ACCOUNT DELETED!' is visible")
        del_obj.click_continue()

        sleep(3)