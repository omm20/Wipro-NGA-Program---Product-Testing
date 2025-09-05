import pytest
from time import sleep
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.signup_login_page import SignupLoginPage
from pages.account_created_page import AccountCreatedPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from pages.account_deleted_page import AccountDeletedPage
@pytest.mark.usefixtures('setup')
class TestPlaceOrderRegisterCheckout:

    def test_place_order_register_checkout(self ):
        home = HomePage(self.driver)
        cart = CartPage(self.driver)
        signup = SignupLoginPage(self.driver)
        account_created = AccountCreatedPage(self.driver)
        checkout = CheckoutPage(self.driver)
        payment = PaymentPage(self.driver)
        account_deleted = AccountDeletedPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible")
        sleep(2)
        # Step 4: Add first product
        home.add_first_product_to_cart()
        home.click_continue_shopping()

        # Step 5: Click Cart
        home.click_cart()

        # Step 6: Verify Cart page
        assert cart.is_cart_visible()
        print("Cart page visible")
        sleep(2)

        # Step 7: Proceed to Checkout
        cart.click_proceed_to_checkout()

        # Step 8: Register / Login
        cart.click_register_login()

        # Step 9: Fill Signup form & create account
        signup.signup_new_user("TestUser", "testuser021350@mail.com", "password123")

        # Step 10: Verify Account Created
        assert account_created.is_account_created()
        account_created.click_continue()
        (2)

        # Step 11: Verify Logged in as
        # You can add locator check here if needed

        # Step 12: Again go to Cart
        home.click_cart()

        # Step 13: Proceed to Checkout
        cart.click_proceed_to_checkout()

        # Step 14: Verify Address & Order
        assert checkout.is_address_visible()
        assert checkout.is_review_order_visible()
        (2)

        # Step 15: Enter comment and place order
        checkout.enter_comment("Please deliver fast")
        sleep(2)
        checkout.click_place_order()

        # Step 16 + 17: Enter Payment details and Pay
        payment.enter_payment_details_and_pay("Test User", "4111111111111111", "123", "12", "2025")

        # Step 18: Verify success message
        assert payment.is_order_successful()
        print("Order placed successfully")
        sleep(2)
        
        # Step 19: Delete account
        account_deleted.delete_account()

        # Step 20: Verify Account Deleted
        assert account_deleted.is_account_deleted()
        account_deleted.click_continue()
        print(" Account deleted successfully")
        sleep(2)
        
