import re

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


class GoogleAccountPage:
    def __init__(self, page: Page):
        self.page = page

    @property
    def account_chooser_title(self):
        return self.page.get_by_text("Choose an account")

    @property
    def signin_with_google_title(self):
        return self.page.get_by_text("Sign in with Google")

    @property
    def signing_back_in_title(self):
        return self.page.get_by_text("You're signing back in")

    @property
    def use_another_account_button(self):
        return self.page.get_by_text("Use another account")

    @property
    def continue_button(self):
        return self.page.get_by_role(
            "button",
            name=re.compile("^(Continue|\u041f\u0440\u043e\u0434\u043e\u0432\u0436\u0438\u0442\u0438)$"),
        )

    @property
    def email_input(self):
        return self.page.locator("#identifierId")

    @property
    def next_button(self):
        return self.page.get_by_role(
            "button",
            name=re.compile("^(Next|\u0414\u0430\u043b\u0456)$"),
        )

    @property
    def cancel_button(self):
        return self.page.get_by_role("button", name="Cancel")

    @property
    def privacy_link(self):
        return self.page.get_by_role("link", name="Privacy")

    @property
    def terms_link(self):
        return self.page.get_by_role("link", name="Terms")

    @property
    def help_link(self):
        return self.page.get_by_role("link", name="Help")

    def account_by_email(self, email: str):
        return self.page.get_by_text(email)

    def choose_account_by_email(self, email: str):
        self.account_by_email(email).click()

    def choose_or_enter_account(self, email: str, timeout: int = 30000):
        try:
            self.account_by_email(email).wait_for(state="visible", timeout=5000)
            self.choose_account_by_email(email)
            return
        except PlaywrightTimeoutError:
            pass

        self.email_input.wait_for(state="visible", timeout=timeout)
        self.email_input.click()
        self.email_input.press_sequentially(email, delay=100)
        self.next_button.click()

    def continue_to_app(self):
        self.continue_button.click()
