import pytest
from pages.home_page import HomePage
from time import sleep

class TestSubscription: #TESTCASE--10

    @pytest.mark.usefixtures("setup")
    def test_verify_subscription(self):
        home = HomePage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 4: Scroll to footer
        home.scroll_to_subscription()
        print("Scrolled down to footer")

        # Step 5: Verify 'SUBSCRIPTION' text
        assert home.is_subscription_visible()
        print("SUBSCRIPTION' text is visible")
        sleep(2)

        # Step 6: Enter email and click arrow
        home.enter_subscription_email("testemail123@example.com")
        print("Entered email and clicked subscribe")
        sleep(2)

        # Step 7: Verify success message
        assert home.is_subscription_success_visible()
        print("Subscription success message is visible")
        sleep(2)
