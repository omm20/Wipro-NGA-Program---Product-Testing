from selenium.webdriver.common.by import By

class BrandPage:
    def __init__(self, driver):
        self.driver = driver

    # Locators
    brand_list = (By.CSS_SELECTOR, ".brands_products .nav li a")
    brand_header = (By.CSS_SELECTOR, "h2.title.text-center")

    # Actions
    def are_brands_visible(self):
        brands = self.driver.find_elements(*self.brand_list)
        return len(brands) > 0

    def click_brand_by_name(self, brand_name):
        brands = self.driver.find_elements(*self.brand_list)
        for brand in brands:
            if brand_name.lower() in brand.text.lower():
                brand.click()
                return True
        return False

    def is_brand_page_visible(self, expected_text):
        try:
            header = self.driver.find_element(*self.brand_header).text.strip()
            print(f"\n Expected: {expected_text}, Actual: {header}\n")
            return expected_text.lower() in header.lower()
        except:
            return False
