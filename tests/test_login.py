import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
import allure
from pages.button1_page import ButtonPage


# Check the email is visible when the  page loads
@pytest.mark.smoke
def test_email(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.email_exists()

users = ['user1@mail.com', 'user3@mail.com', 'user4@mail.com']
passws = ['password1', 'password2', 'password3']

def generate_pairs():
    pairs = []
    for user in users:
        for passw in passws:
            pairs.append(pytest.param((user, passw), id=f'{user}, {passws}'))
    return pairs


@pytest.mark.skip
@pytest.mark.parametrize('creds', generate_pairs())

# Enter username
def test_filling(page:Page, creds):
    login, passw = creds
    login_page = LoginPage(page)
    login_page.open()
    login_page.email_exists()
    #login_page.password_exists()

def enter_email(self, email):
        self.email.fill(email)


def test_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.title_exists()
    login_page.email_exists()

def test_button1(page: Page):
    test_button1()