import pytest
from pages.home_page import HomePage
from pages.cart_page import CartPage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestAddFromRecommended:

    def test_add_from_recommended(self):
        home = HomePage(self.driver)
        cart = CartPage(self.driver)

        # Step 1 & 2: Launch browser + Navigate
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 3: Scroll to bottom
        home.scroll_to_recommended()

        # Step 4: Verify Recommended items visible
        assert home.is_recommended_visible()
        print("Recommended items section is visible")
        sleep(2)

        # Step 5: Add to cart from Recommended section
        home.add_recommended_product_to_cart()
        

        # Step 6: Click 'View Cart'
        home.click_view_cart()
        sleep(2)
        

        # Step 7: Verify product is in cart
        assert cart.is_cart_visible()
        print("Product successfully added to cart from Recommended section")
