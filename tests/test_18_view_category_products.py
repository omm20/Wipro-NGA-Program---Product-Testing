import pytest
from time import sleep
from pages.home_page import HomePage
from pages.category_page import CategoryPage

@pytest.mark.usefixtures("setup")
class TestViewCategoryProducts:

    def test_view_category_products(self):
        home = HomePage(self.driver)
        category = CategoryPage(self.driver)

        # Step 3: Verify categories are visible
        assert home.are_categories_visible()
        print(" Categories are visible on left sidebar")
        sleep(2)

        # Step 4: Click on 'Women' category
        home.click_women_category()
        print(" Clicked on 'Women' category")

        # Step 5: Click on Dress subcategory under Women
        home.click_women_dress()
        print(" Clicked on 'Women -> Dress' category")

       # Step 6: Verify Women - Dress products page
        element_text= self.driver.find_element("xpath","/html/body/section/div/div[2]/div[2]/div/h2").text 
        assert "WOMEN -  DRESS PRODUCTS" in element_text
       # print(element_text)
        
         
        print(" Verified category page 'WOMEN - DRESS PRODUCTS'")
        sleep(2)
        

        # Step 7: Click on sub-category under Men (e.g., T-shirts)
        home.click_men_category()
        sleep(2)
        home.click_men_tshirts()
        print(" Clicked on 'Men -> T-shirts' category")

        #Step 8: Verify Men category page
       
        element_text= self.driver.find_element("xpath","/html/body/section/div/div[2]/div[2]/div/h2").text 
        assert "MEN -  TSHIRTS PRODUCTS" in element_text
        print(" Verified category page 'MEN - TSHIRTS PRODUCTS'")
        