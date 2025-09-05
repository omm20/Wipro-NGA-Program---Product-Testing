import pytest
from pages.case_page import CasePage
from pages.home_page import HomePage
from time import sleep
@pytest.mark.usefixtures('setup')

class TestCase7:
    def test_case_page(self):
        home_page_obj = HomePage(self.driver)
        test_page=CasePage(self.driver)
        

        # 3.
        home_page_obj.home_page()
        sleep(1)
        title = self.driver.title
        assert title == 'Automation Exercise'
        print('Verify that home page is visible successfully')
        test_page.click_case_page()
        test_page.verify_test_title()
    
    
    
        sleep(5)
        