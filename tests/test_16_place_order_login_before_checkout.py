import pytest
from time import sleep
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage

@pytest.mark.usefixtures("setup")
class TestPlaceOrderLoginBeforeCheckout:

    def test_place_order_login_checkout(self):
        home = HomePage(self.driver)
        login = LoginPage(self.driver)
        cart = CartPage(self.driver)
        checkout = CheckoutPage(self.driver)
        payment = PaymentPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible")

        # Step 4: Click Signup/Login
        home.click_signup_login()

        # Step 5: Login with credentials
        login.login("userO@mail.com", "userO@123")

        # Step 6: Verify logged in as username
        assert home.is_logged_in_as_safe("TestUser")
        print("Login successful")

        # Step 7: Add product to cart
        home.add_first_product_to_cart()
        home.click_continue_shopping()

        # Step 8: Go to Cart
        home.click_cart()

        # Step 9: Verify Cart page
        assert cart.is_cart_visible()
        print("Cart page visible")

        # Step 10: Proceed to Checkout
        cart.click_proceed_to_checkout()

        # Step 11: Verify Address & Order
        assert checkout.is_address_visible()
        assert checkout.is_review_order_visible()
        print("Address and Review Order visible")

        # Step 12: Enter description & place order
        checkout.enter_comment("Please deliver between 9am - 5pm")
        checkout.click_place_order()

        # Step 13: Enter payment details
        payment.enter_payment_details_and_pay(
            "Test User", "4111111111111111", "123", "12", "2026"
        )

        # Step 15: Verify success message
        assert payment.is_order_successful()
        print("Order placed successfully!")
