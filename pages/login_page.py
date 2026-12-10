from playwright.sync_api import Page, expect

# Opens Login page
class LoginPage:
    def __init__(self, page):
        self.page = page
    def open(self):
       self.page.goto("https://www.qa-practice.com/elements/input/email")

# Mail is visible
    def email_exists(self):
        email = self.page.locator('#id_email')
        expect(email).to_be_visible()

# Title is visible
    def title_exists(self):
            title = self.page.locator("h1")
            expect(title).to_be_visible()

# Enter email
    def enter_email(self, email):
        self.email.fill(email)

# Password is visible
    def passwordtab_exists(self):
        passwordtab = self.page.get_by_role('link','Password field')
        expect(passwordtab).to_be_visible()
    def click_password(self):
        self.passwordtab.click()
    def password_exists(self):
        password = self.page.locator('#id_password')
        expect(password).to_be_visible()

# Enter password
    def enter_password(self, password):
        self.passwordfield.fill(password)
