from selenium.webdriver.common.by import By
from base.base_page import BasePage

class CategoryPage(BasePage):
    CATEGORY_TITLE = (By.XPATH, "//h2[@class='title text-center']")
    CATEGORY_TITLE_TSHIRT=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div/h2')

    def is_category_page_visible(self, expected_text):
        actual_text = self.get_text(self.CATEGORY_TITLE).strip()
        actual_text = self.get_text(self.CATEGORY_TITLE_TSHIRT).strip()
        print(f"DEBUG: Expected = {expected_text}, Actual = {actual_text}")
        return expected_text.lower() in actual_text.lower()
