from playwright.sync_api import Page, expect

from pages.yoy.auth.signin_page import YoySigninPage


class TestYoySigninPage:
    def test_signin_page_loaded(self, page: Page):
        signin_page = YoySigninPage(page)
        failures = []

        signin_page.open()

        self.check_url(
            "signin page url",
            page,
            signin_page.BASE_URL + signin_page.PATH,
            failures,
        )

        visible_checks = {
            "shell header": signin_page.shell_header,
            "home link": signin_page.home_link,
            "page heading": signin_page.page_heading,
            "signin title": signin_page.signin_title,
            "signin view": signin_page.signin_view,
            "google button": signin_page.google_button,
            "linkedin button": signin_page.linkedin_button,
            "divider": signin_page.divider,
            "divider label": signin_page.divider_label,
            "email form": signin_page.email_form,
            "email input": signin_page.email_input,
            "submit button": signin_page.submit_button,
            "submit button label": signin_page.submit_button_label,
            "terms link": signin_page.terms_link,
            "privacy link": signin_page.privacy_link,
            "footer": signin_page.footer,
            "app version": signin_page.app_version,
            "footer privacy link": signin_page.nav_privacy_link,
            "footer terms link": signin_page.nav_terms_link,
        }

        for name, locator in visible_checks.items():
            self.check_visible(name, locator, failures)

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
