from playwright.sync_api import Locator, Page, expect


class YoyBasePage:
    BASE_URL = "https://test.yoy.events"
    WAIT_AFTER_OPEN_MS = 5 * 60 * 1000

    def __init__(self, page: Page):
        self.page = page

    def open_url(self, path: str = "/"):
        self.page.goto(f"{self.BASE_URL}{path}")
        # self.page.wait_for_timeout(self.WAIT_AFTER_OPEN_MS)

    @property
    def page_title(self):
        return self.page.locator("h1")

    def is_visible(self, locator, timeout: int = 2000) -> bool:
        try:
            locator.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def expect_elements_visible(self, elements: dict[str, Locator], context: str):
        failures = []
        for name, locator in elements.items():
            try:
                expect(locator).to_be_visible()
            except AssertionError as error:
                failures.append(f"{name}: {error}")

        assert not failures, f"Failed checks on {context}:\n" + "\n".join(failures)
