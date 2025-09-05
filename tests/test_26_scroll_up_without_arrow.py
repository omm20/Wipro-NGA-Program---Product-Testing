import pytest
from pages.home_page import HomePage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestScrollUpWithoutArrow:

    def test_scroll_up_without_arrow(self):
        home = HomePage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page is visible successfully")
        sleep(2)

        # Step 4: Scroll down page to bottom
        home.scroll_to_bottom()

        # Step 5: Verify 'SUBSCRIPTION' is visible
        assert home.is_subscription_visible()
        print("'SUBSCRIPTION' section is visible")
        sleep(2)

        # Step 6: Scroll up page to top (without arrow)
        home.scroll_to_top()

        # Step 7: Verify page is scrolled up and correct text is visible
        assert home.is_full_fledged_text_visible()
        print("'Full-Fledged practice website for Automation Engineers' is visible at top")
        sleep(2)
