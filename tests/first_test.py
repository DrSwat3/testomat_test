from playwright.sync_api import Page, expect


def test_login_with_invalid_password(page: Page):
    page.goto("https://testomat.io")

    expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()
    expect(page.get_by_text(text="Log in", exact=True)).to_be_visible()
    page.get_by_text(text="Log in", exact=True).click()

    page.locator("#content-desktop #user_email").fill("samsungs20ultraoleksii@gmail.com")
    page.locator("#content-desktop #user_password").fill("False password")
    page.get_by_role(role="button", name="Sign in").click()

    expect(page.locator("#content-desktop").get_by_text("Invalid email or password.")).to_be_visible()