import pytest
from time import sleep
from pages.home_page import HomePage
from pages.brand_page import BrandPage

@pytest.mark.usefixtures("setup")
class TestViewBrandProducts:

    def test_view_brand_products(self):
        home = HomePage(self.driver)
        brand = BrandPage(self.driver)

        # Step 3: Click 'Products' button
        home.click_products()
        print(" Clicked on 'Products' button")
        sleep(2)

        # Step 4: Verify brands are visible
        assert brand.are_brands_visible()
        print(" Brands are visible on left sidebar")
        sleep(2)

        # Step 5: Click on any brand (e.g., 'Polo')
        assert brand.click_brand_by_name("Polo")
        print(" Clicked on 'Polo' brand")
        sleep(2)

        # Step 6: Verify Polo brand page
        # element_text=self.driver.find_element("xpath",'/html/body/section/div/div[2]/div[2]/div/h2 ')
        # print(element_text)
        assert brand.is_brand_page_visible("BRAND -  POLO PRODUCTS")
        print(" Verified 'Polo' brand products are displayed")
        sleep(2)

        # Step 7: Click another brand (e.g., 'H&M')
        assert brand.click_brand_by_name("H&M")
        print(" Clicked on 'H&M' brand")
        sleep(2)

        # Step 8: Verify H&M brand page
        # element_text=self.driver.find_element("xpath",'/html/body/section/div/div[2]/div[2]/div/h2')
        # print(element_text)
        assert brand.is_brand_page_visible("BRAND - H&M PRODUCTS")
        print(" Verified 'H&M' brand products are displayed")
