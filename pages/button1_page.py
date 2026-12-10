from playwright.sync_api import Page, expect

# Opens page with button
class ButtonPage:
    def __init__(self, page):
        self.page = page
    def open(self):
       self.page.goto("https://www.qa-practice.com/elements/button/simple")

# Button is visible
    def button1_exists(self):
        button1 = self.page.locator('#submit-id-submit')
        expect(button1).to_be_visible()