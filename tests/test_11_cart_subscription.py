import pytest
from pages.cart_page import CartPage
from pages.home_page import HomePage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestCartSubscription: #TESTCASE---11

    
    def test_verify_cart_subscription(self):
        home = HomePage(self.driver)
        cart = CartPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 4: Click 'Cart' button and scroll to footer
        cart.click_cart()
        cart.scroll_to_subscription()
        print("Clicked Cart button and scrolled to footer")

        # Step 5: Verify 'SUBSCRIPTION' text
        assert cart.is_subscription_visible()
        print("SUBSCRIPTION' text is visible")
        sleep(2)

        # Step 6: Enter email and click arrow
        cart.enter_subscription_email("testemail123@example.com")
        print("Entered email and clicked subscribe")

        # Step 7: Verify success message
        assert cart.is_subscription_success_visible()
        print("Subscription success message is visible")
        sleep(2)
