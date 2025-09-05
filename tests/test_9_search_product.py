import pytest
from base.base_page import BasePage
from pages.home_page import HomePage
from pages.products_page import ProductsPage
@pytest.mark.usefixtures('setup')
class TestSearchProduct: #TESTCASE---9

    def test_search_product(self):
        home = HomePage(self.driver)
        products = ProductsPage(self.driver)

        # Step 3: Verify home page is visible
        assert home.is_home_visible()
        print("Home page visible successfully")

        # Step 4: Click on 'Products' button
        home.click_products()

        # Step 5: Verify navigated to ALL PRODUCTS page
        assert products.is_all_products_visible()
        print(" Navigated to ALL PRODUCTS page successfully")

        # Step 6: Enter product name in search input and click search
        products.search_product("Dress")
        assert products.is_searched_products_visible()


        # Step 8: Verify all products related to search are visible
        total_products = len(products.finf_multiple_web_elements(products.SEARCHED_PRODUCT_LIST))
        print(f" All products related to search are visible (Total found: {total_products})")
        assert total_products > 0
