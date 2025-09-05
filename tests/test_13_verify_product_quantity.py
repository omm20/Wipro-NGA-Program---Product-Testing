import pytest
from pages.home_page import HomePage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage
from time import sleep

@pytest.mark.usefixtures("setup")
class TestProductQuantity:

    def test_product_quantity_in_cart(self):
        home = HomePage(self.driver)
        product_detail = ProductDetailPage(self.driver)
        cart = CartPage(self.driver)

        # Step 3: Verify home page
        assert home.is_home_visible()
        print("Step 3: ✅ Home page visible successfully")
        sleep(2)

        # Step 4: Click 'View Product' on first product
        home.click_first_view_product()
        sleep(2)

        # Step 5: Verify product detail page is opened
        assert product_detail.is_product_details_visible()
        print("Product detail page opened")

        # Step 6: Increase quantity to 4
        product_detail.set_quantity(4)
        print(" Quantity set to 4")
        sleep(4)

        # Step 7: Click 'Add to cart'
        product_detail.click_add_to_cart()
        sleep(2)

        # Step 8: Click 'View Cart'
        product_detail.click_view_cart()
        sleep(2)

        # Step 9: Verify quantity in cart
        product_name = "Blue Top"  # replace with actual first product name if needed
        qty_in_cart = cart.get_product_quantity(product_name)
        assert qty_in_cart == 4
        print(f"Product '{product_name}' has correct quantity ({qty_in_cart}) in cart")
