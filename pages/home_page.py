from playwright.sync_api import Page, expect

MENU = '.GC009_1_oc-menu-open__bwDOX'

# Opens Main page
class HomePage:
    def __init__(self, page):
        self.page = page
    def open(self):
       self.page.goto("https://www.qa-practice.com/")


# Hello visible
    def hello_exists(self):
        hello = self.page.get_by_role("heading", name="Hello!", exact=True)
        expect(hello).to_be_visible()
