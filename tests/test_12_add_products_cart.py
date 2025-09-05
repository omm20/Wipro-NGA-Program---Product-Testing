import pytest
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from time import sleep

class TestAddProductsCart:

    @pytest.mark.usefixtures("setup")
    def test_add_products_to_cart(self):
        home = HomePage(self.driver)
        products = ProductsPage(self.driver)
        cart = CartPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Home page visible successfully")
        sleep(2)

        # Step 4: Click 'Products' button
        home.click_products()
        print("Clicked 'Products' button")

        # Step 5: Hover over first product and add to cart
        #products.hover_and_add_to_cart(products.FIRST_PRODUCT)
        self.driver.execute_script("window.scrollBy(0,500)")
        
        self.driver.find_element("xpath","/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[1]/div[1]/a").click()
        
        
        cart.click_continue_shopping()
        sleep(2)
        print("First product added and 'Continue Shopping' clicked")

        # Step 7: Hover over second product and add to cart
        products.hover_and_add_to_cart(products.SECOND_PRODUCT)
        cart.click_view_cart()
        sleep(2)
        print("Second product added and 'View Cart' clicked")

        # Step 9: Verify both products in cart
        total_products = cart.get_cart_products_count()
        assert total_products == 2
        sleep(2)
        print(f"Both products are added to cart (Total: {total_products})")
        
        products_details = cart.get_cart_products_details()
        for idx, details in enumerate(products_details, 1):
            print(f"Product {idx}: Name={details['name']}, Price={details['price']}, Quantity={details['quantity']}, Total={details['total']}")
            assert details['price'] != ""
            assert details['quantity'] != ""
            assert details['total'] != ""
        print("Prices, quantities, and totals verified successfully")
