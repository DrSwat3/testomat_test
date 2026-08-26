from playwright.sync_api import Page, expect

from data.yoy_test_data import YOY_LOGIN_EMAIL
from pages.yoy.auth.email_code_verification_page import YoyEmailCodeVerificationPage
from pages.yoy.auth.signin_page import YoySigninPage


class TestYoyEmailCodeVerificationPage:
    def test_email_code_verification_page_loaded(self, page: Page):
        signin_page = YoySigninPage(page)
        verification_page = YoyEmailCodeVerificationPage(page)
        failures = []

        signin_page.open()
        signin_page.request_code_for_email(YOY_LOGIN_EMAIL)

        self.check_url(
            "email code verification page url",
            page,
            verification_page.BASE_URL + verification_page.PATH,
            failures,
        )

        visible_checks = {
            "shell header": verification_page.shell_header,
            "home link": verification_page.home_link,
            "page heading": verification_page.page_heading,
            "email code verification view": verification_page.verification_view,
            "change email button": verification_page.change_email_button,
            "sent email": verification_page.sent_email,
            "email code verification form": verification_page.verification_form,
            "email code input": verification_page.verification_code_input,
            "verify button label": verification_page.verify_button_label,
            "resend timer": verification_page.resend_timer,
            "terms link": verification_page.terms_link,
            "privacy link": verification_page.privacy_link,
            "footer": verification_page.footer,
            "app version": verification_page.app_version,
            "footer privacy link": verification_page.nav_privacy_link,
            "footer terms link": verification_page.nav_terms_link,
        }

        for name, locator in visible_checks.items():
            self.check_visible(name, locator, failures)

        self.check_text(
            "sent email value",
            verification_page.sent_email,
            YOY_LOGIN_EMAIL,
            failures,
        )

        assert not failures, "Failed checks:\n" + "\n".join(failures)

    def check_url(self, name, page: Page, expected_url: str, failures: list[str]):
        try:
            expect(page).to_have_url(expected_url)
            print(f"PASS: {name}")
        except AssertionError as error:
            print(f"FAIL: {name}")
            failures.append(f"{name}: {error}")

    def check_visible(self, name, locator, failures: list[str]):
        try:
            expect(locator).to_be_visible()
            print(f"PASS: {name}")
        except AssertionError as error:
            print(f"FAIL: {name}")
            failures.append(f"{name}: {error}")

    def check_text(self, name, locator, expected_text: str, failures: list[str]):
        try:
            expect(locator).to_contain_text(expected_text)
            print(f"PASS: {name}")
        except AssertionError as error:
            print(f"FAIL: {name}")
            failures.append(f"{name}: {error}")
