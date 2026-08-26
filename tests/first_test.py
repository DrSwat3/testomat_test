from playwright.sync_api import Page, expect
EMAIL = "samsungs20ultraoleksii@gmail.com"
PASSWORD = "Enigma2000!!!!"
SIGN_IN_URL = "https://app.testomat.io/users/sign_in"

class TestLogin:
    def test_login_with_invalid_password(self, page: Page):
        page.goto("https://testomat.io")
        expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()
        expect(page.get_by_text(text="Log in", exact=True)).to_be_visible()

        page.get_by_text(text="Log in", exact=True).click()
        page.locator("#content-desktop #user_email").fill(EMAIL)
        page.locator("#content-desktop #user_password").fill("False password")
        page.get_by_role(role="button", name="Sign in").click()

        expect(page.locator("#content-desktop").get_by_text("Invalid email or password.")).to_be_visible()

    def test_login_with_valid_password(self, page: Page):
        page.goto("https://testomat.io")

        expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()
        expect(page.get_by_text(text="Log in", exact=True)).to_be_visible()
        page.get_by_text(text="Log in", exact=True).click()

        page.locator("#content-desktop #user_email").fill(EMAIL)
        page.locator("#content-desktop #user_password").fill(PASSWORD)
        page.get_by_role(role="button", name="Sign in").click()

        expect(page.get_by_text("Signed in successfully")).to_be_visible()

class TestProjects:
    def test_search_project_in_company(self, page: Page):
        self.open_home_page(page)
        self.login_user(page, email="drswat3@gmail.com", password=PASSWORD)

        target_project = "python manufacture"

        self.search_for_project(page, target_project)

        expect(page.get_by_role("heading", name=target_project)).to_be_visible()


    def test_should_be_possible_to_open_free_project(self, page: Page):
        self.open_home_page(page)
        self.login_user(page, email="drswat3@gmail.com", password=PASSWORD)

        target_project = "python manufacture"

        page.locator("#company_id").click()
        page.locator("#company_id").select_option("Free Projects")

        self.search_for_project(page, target_project)

        expect(page.get_by_role("heading", name=target_project)).to_be_hidden()
        expect(page.get_by_text("You have not created any projects yet")).to_be_visible(timeout=10000)


    def search_for_project(self, page: Page, target_project: str):
        expect(page.get_by_role("searchbox", name="Search")).to_be_visible()
        page.locator("#content-desktop #search").fill(target_project)


    def open_home_page(self, page: Page):
        page.goto("https://app.testomat.io/users/sign_in")


    def login_user(self, page: Page, email: str, password: str):
        page.locator("#content-desktop #user_email").fill(email)
        page.locator("#content-desktop #user_password").fill(password)
        page.get_by_role("button", name="Sign in").click()