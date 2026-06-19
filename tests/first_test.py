from playwright.sync_api import Page, expect

class TestLogin:
    def test_login_with_invalid_password(self, page: Page):
        page.goto("https://testomat.io")
        expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()
        expect(page.get_by_text(text="Log in", exact=True)).to_be_visible()

        page.get_by_text(text="Log in", exact=True).click()
        page.locator("#content-desktop #user_email").fill("samsungs20ultraoleksii@gmail.com")
        page.locator("#content-desktop #user_password").fill("False password")
        page.get_by_role(role="button", name="Sign in").click()

        expect(page.locator("#content-desktop").get_by_text("Invalid email or password.")).to_be_visible()

    def test_login_with_valid_password(self, page: Page):
        page.goto("https://testomat.io")

        expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()
        expect(page.get_by_text(text="Log in", exact=True)).to_be_visible()
        page.get_by_text(text="Log in", exact=True).click()
        # page.get_by_label("Email", exact=True)

        page.locator("#content-desktop #user_email").fill("samsungs20ultraoleksii@gmail.com")
        page.locator("#content-desktop #user_password").fill("Enigma2000!!!!")
        page.get_by_role(role="button", name="Sign in").click()

        expect(page.get_by_text("Signed in successfully")).to_be_visible()

