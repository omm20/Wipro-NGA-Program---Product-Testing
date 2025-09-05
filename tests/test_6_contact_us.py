import pytest
from pages.home_page import HomePage
from pages.contact_us_page import ContactUsPage
from config.config import Config
import os

@pytest.mark.usefixtures("setup")
class TestContactUsForm: #TESTCASE ---6
    def test_contact_us_form_submission(self):
        home = HomePage(self.driver)
        contact = ContactUsPage(self.driver)

        # 
        name = "Test User"
        email = "testuser@test.com"
        subject = "Test Subject"
        message = "This is a test message for automation."
        file_path = os.path.join(os.getcwd(), "test_upload.txt")  # Ensure this file exists
        success_message = "Success! Your details have been submitted successfully."

        # # Step 1 & 2: Launch browser and navigate
        # home.load_homepage(Config.BASE_URL)

        # # Step 3: Verify home page is visible
        # assert home.is_home_visible()

        # Step 4: Click on 'Contact Us'
        contact.click_contact_us()
        
        # Step 5: Verify 'GET IN TOUCH' is visible
        assert contact.is_get_in_touch_visible()
        print("Verify 'GET IN TOUCH' is visible")


        # Step 6 & 7: Fill form and upload file
        contact.fill_contact_form(name, email, subject, message, file_path)

        # Step 8: Click 'Submit'
        contact.click_submit()

        # Step 9: Accept alert
        contact.accept_alert()

        # Step 10: Verify success message
        assert contact.is_success_message_visible()  # Page method already checks the element
        print(" Verify success message 'Success! Your details have been submitted successfully.' is visible")

        # Step 11: Click 'Home' and verify landing
        contact.click_home()
        print(". Click 'Home' button and verify that landed to home page successfully")
