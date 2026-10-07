from playwright.sync_api import Page
from pages.contactus_page import ContactPage


# Check the Hello is visible when the main page loads
def test_hello(page: Page):
    contactus_page = ContactPage(page)
    contactus_page.open()
    contactus_page.contact_exists()