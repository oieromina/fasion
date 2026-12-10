import pytest
from playwright.sync_api import Page
from pages.home_page import HomePage


# Check the Hello is visible when the main page loads
@pytest.mark.smoke
def test_hello(page: Page):
    main_page = HomePage(page)
    main_page.open()
    main_page.hello_exists()

