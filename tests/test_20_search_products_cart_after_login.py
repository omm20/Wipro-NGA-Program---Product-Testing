import pytest
from time import sleep
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

@pytest.mark.usefixtures("setup")
class TestSearchProductsCartAfterLogin:

    def test_search_products_cart_after_login(self):
        home = HomePage(self.driver)
        products = ProductsPage(self.driver)
        cart = CartPage(self.driver)
        login = LoginPage(self.driver)

        # Step 3: Click on 'Products'
        home.click_products()
        print(" Clicked on 'Products'")
        sleep(2)

        # Step 4: Verify ALL PRODUCTS page
        assert products.is_all_products_visible()
        print(" Verified ALL PRODUCTS page")
        sleep(2)

        # Step 5: Search product
        products.search_product("Dress")
        print(" Searched for 'Dress'")
        sleep(2)

        # Step 6: Verify 'SEARCHED PRODUCTS'
        assert products.is_searched_products_visible()
        print(" Verified SEARCHED PRODUCTS visible")

        # Step 7: Verify search results
        assert products.are_search_results_displayed()
        print(" Verified search results displayed")

        # Step 8: Add products to cart
        products.add_all_search_results_to_cart()
        print(" Added all searched products to cart")
        sleep(2)
        
        home.click_continue_shopping()

        # Step 9: Go to cart and verify
        home.click_cart()
        assert cart.are_products_visible_in_cart()
        print(" Verified products are in cart")
        sleep(2)

        # Step 10: Click Signup/Login
        home.click_signup_login()
        login.login("userO@gmail.com", "userO@123")
        print(" Logged in successfully")
        sleep(4)

        # Step 11: Again go to cart
        home.click_cart()

        # Step 12: Verify products still in cart
        assert cart.get_cart_products_details()
        print(" Verified products are still in cart after login")
        sleep(2)

        # Step 13: Remove all products
        cart.remove_all_products_from_cart()
        sleep(2)

        # Step 14: Verify cart is empty
        cart.is_cart_empty_message_visible()
        print(" Verified cart is empty after removing products")
