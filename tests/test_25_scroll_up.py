import pytest
from pages.home_page import HomePage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestScrollUp:

    def test_scroll_up_arrow_functionality(self):
        home = HomePage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page is visible successfully")
        sleep(2)

        # Step 4: Scroll down page to bottom
        home.scroll_to_bottom()

        # Step 5: Verify 'SUBSCRIPTION' is visible
        assert home.is_subscription_visible()
        sleep(2)
        print("'SUBSCRIPTION' section is visible")
        
        

        # Step 6: Click on arrow at bottom right side to move upward
        home.click_scroll_up_arrow()

        # Step 7: Verify page is scrolled up and correct text is visible
        assert home.is_full_fledged_text_visible()
        print("'Full-Fledged practice website for Automation Engineers' is visible at top")
        sleep(2)
