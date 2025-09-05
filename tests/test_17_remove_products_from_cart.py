import pytest
from time import sleep
from pages.home_page import HomePage
from pages.cart_page import CartPage

@pytest.mark.usefixtures("setup")
class TestRemoveProductsFromCart:

    def test_remove_products_from_cart(self):
        home = HomePage(self.driver)
        cart = CartPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 4: Add products to cart
        home.add_first_product_to_cart()
        home.click_continue_shopping()
       

        # Step 5: Click 'Cart' button
        home.click_cart()
        print(" Clicked on Cart button")

        # Step 6: Verify Cart page is displayed
        assert cart.is_cart_visible()
        print("Cart page is displayed")
        sleep(2)

        # Step 7: Click 'X' button to remove product
        cart.remove_product()
        print(" Removed first product from cart")
        sleep(2)

        # Step 8: Verify product is removed
        assert cart.is_cart_empty()
        print(" Verified product removed, cart is empty")
