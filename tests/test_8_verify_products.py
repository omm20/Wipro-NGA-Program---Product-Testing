import pytest
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage

@pytest.mark.usefixtures("setup")
class TestVerifyProducts:  #TESTCASE --8

    def test_verify_products_and_detail_page(self):
        home = HomePage(self.driver)
        products = ProductsPage(self.driver)
        product_detail = ProductDetailPage(self.driver)

        # Step 3: Verify home page is visible
        assert home.is_home_visible()
        print(" Home page visible successfully")

        # Step 4: Click on 'Products' button
        home.click_products()

        # Step 5: Verify navigated to ALL PRODUCTS page
        assert products.is_all_products_visible()
        print(" Navigated to ALL PRODUCTS page successfully")

        # Step 6: Verify product list is visible
        assert products.is_product_list_visible()
        total_products = len(products.finf_multiple_web_elements(products.PRODUCT_LIST))
        print(f"Products list is visible (Total products found: {total_products})")

        # Step 7: Click 'View Product' of first product and handle modal
        products.click_first_view_product()

       
        product_detail = ProductDetailPage(self.driver)
        assert product_detail.is_product_details_visible()
        print(" Product detail page shows all required details")
