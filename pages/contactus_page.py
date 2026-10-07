from playwright.sync_api import Page, expect

MENU = '.GC009_1_oc-menu-open__bwDOX'

# Opens Main page
class ContactPage:
    def __init__(self, page):
        self.page = page
    def open(self):
       self.page.goto("https://www.qa-practice.com/contact/")


# Hello visible
    def contact_exists(self):
        hello = self.page.get_by_role("heading", name=" Contact us ", exact=True)
        expect(hello).to_be_visible()