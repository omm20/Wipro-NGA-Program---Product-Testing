import pytest
from pages.home_page import HomePage
from pages.products_page import ProductsPage

@pytest.mark.usefixtures("setup")
class TestAddReviewOnProduct:

    def test_add_review(self):
        home = HomePage(self.driver)
        products = ProductsPage(self.driver)

        # Step 1 & 2: Launch browser + Navigate
        assert home.is_home_visible()
        print("Home page visible successfull")
        
        # Step 3: Click on 'Products' button
        home.click_products()

        # Step 4: Verify ALL PRODUCTS page
        assert products.is_all_products_visible()

        # Step 5: Click 'View Product' (first product)
        products.click_first_view_product()
        

        # Step 6: Verify 'Write Your Review' visible
        assert products.is_write_review_visible()

        # Step 7 & 8: Enter details and submit
        products.submit_review("Omm", "omm@test.com", "This product is awesome!")

        # Step 9: Verify success message
        assert products.is_review_success_message_visible()
        print(" Review submitted successfully")
