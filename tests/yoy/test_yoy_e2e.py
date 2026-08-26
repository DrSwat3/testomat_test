from playwright.sync_api import Page

from pages.yoy.auth.signin_page import YoySigninPage


class TestYoyE2E:
    def test_google_login_flow_starts(self, page: Page):
        signin_page = YoySigninPage(page)

        signin_page.open()
        signin_page.click_google_login()
